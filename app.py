from datetime import datetime, timezone
from pathlib import Path
import sqlite3

from flask import Flask, g, jsonify, render_template, request


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DATABASE = BASE_DIR / "kanban.db"

STATUSES = ("backlog", "todo", "in_progress", "done")


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=False)
    app.config.from_mapping(
        DATABASE=str(DEFAULT_DATABASE),
    )

    if test_config:
        app.config.update(test_config)

    @app.teardown_appcontext
    def close_db(exception=None):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    @app.route("/")
    def index():
        return render_template("index.html", columns=get_columns())

    @app.get("/api/tasks")
    def api_get_tasks():
        tasks = get_tasks()
        return jsonify({"tasks": tasks})

    @app.post("/api/tasks")
    def api_create_task():
        payload = request.get_json(silent=True) or {}
        error = validate_task_payload(payload, partial=False)
        if error:
            return jsonify({"error": error}), 400

        status = payload.get("status", "backlog")
        if status not in STATUSES:
            return jsonify({"error": "Invalid status"}), 400

        sort_order = payload.get("sort_order")
        if sort_order is None:
            sort_order = next_sort_order(status)

        now = utc_now()
        db = get_db()
        cursor = db.execute(
            """
            INSERT INTO tasks
                (title, due_date, tag, notes, status, sort_order, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                payload["title"].strip(),
                clean_optional(payload.get("due_date")),
                clean_optional(payload.get("tag")),
                clean_optional(payload.get("notes")),
                status,
                int(sort_order),
                now,
                now,
            ),
        )
        db.commit()
        return jsonify({"task": get_task(cursor.lastrowid)}), 201

    @app.put("/api/tasks/<int:task_id>")
    def api_update_task(task_id):
        if get_task(task_id) is None:
            return jsonify({"error": "Task not found"}), 404

        payload = request.get_json(silent=True) or {}
        error = validate_task_payload(payload, partial=True)
        if error:
            return jsonify({"error": error}), 400

        allowed = {
            "title": "title",
            "due_date": "due_date",
            "tag": "tag",
            "notes": "notes",
            "status": "status",
            "sort_order": "sort_order",
        }
        updates = []
        values = []
        for key, column in allowed.items():
            if key not in payload:
                continue
            if key == "status" and payload[key] not in STATUSES:
                return jsonify({"error": "Invalid status"}), 400
            value = payload[key]
            if key == "title":
                value = value.strip()
            elif key in ("due_date", "tag", "notes"):
                value = clean_optional(value)
            elif key == "sort_order":
                value = int(value)
            updates.append(f"{column} = ?")
            values.append(value)

        if updates:
            updates.append("updated_at = ?")
            values.append(utc_now())
            values.append(task_id)
            get_db().execute(
                f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?",
                values,
            )
            get_db().commit()

        return jsonify({"task": get_task(task_id)})

    @app.delete("/api/tasks/<int:task_id>")
    def api_delete_task(task_id):
        if get_task(task_id) is None:
            return jsonify({"error": "Task not found"}), 404
        get_db().execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        get_db().commit()
        return "", 204

    @app.post("/api/tasks/reorder")
    def api_reorder_tasks():
        payload = request.get_json(silent=True) or {}
        items = payload.get("tasks")
        if not isinstance(items, list) or not items:
            return jsonify({"error": "tasks must be a non-empty list"}), 400

        db = get_db()
        now = utc_now()
        for item in items:
            task_id = item.get("id")
            status = item.get("status")
            sort_order = item.get("sort_order")
            if not isinstance(task_id, int):
                return jsonify({"error": "Task id is required"}), 400
            if status not in STATUSES:
                return jsonify({"error": "Invalid status"}), 400
            if not isinstance(sort_order, int):
                return jsonify({"error": "sort_order is required"}), 400
            if get_task(task_id) is None:
                return jsonify({"error": f"Task {task_id} not found"}), 404
            db.execute(
                "UPDATE tasks SET status = ?, sort_order = ?, updated_at = ? WHERE id = ?",
                (status, sort_order, now, task_id),
            )
        db.commit()
        return jsonify({"tasks": get_tasks()})

    with app.app_context():
        init_db()

    return app


def get_db():
    if "db" not in g:
        database = app_database()
        database.parent.mkdir(parents=True, exist_ok=True)
        g.db = sqlite3.connect(database)
        g.db.row_factory = sqlite3.Row
    return g.db


def app_database():
    from flask import current_app

    return Path(current_app.config["DATABASE"])


def init_db():
    get_db().execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            due_date TEXT,
            tag TEXT,
            notes TEXT,
            status TEXT NOT NULL DEFAULT 'backlog',
            sort_order INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
        """
    )
    get_db().commit()


def get_task(task_id):
    row = get_db().execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    return row_to_task(row) if row else None


def get_tasks():
    rows = get_db().execute(
        """
        SELECT * FROM tasks
        ORDER BY
            CASE status
                WHEN 'backlog' THEN 0
                WHEN 'todo' THEN 1
                WHEN 'in_progress' THEN 2
                WHEN 'done' THEN 3
                ELSE 4
            END,
            sort_order ASC,
            created_at ASC
        """
    ).fetchall()
    return [row_to_task(row) for row in rows]


def next_sort_order(status):
    row = get_db().execute(
        "SELECT COALESCE(MAX(sort_order), -1) + 1 AS next_order FROM tasks WHERE status = ?",
        (status,),
    ).fetchone()
    return row["next_order"]


def row_to_task(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "due_date": row["due_date"] or "",
        "tag": row["tag"] or "",
        "notes": row["notes"] or "",
        "status": row["status"],
        "sort_order": row["sort_order"],
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
    }


def validate_task_payload(payload, partial):
    if not isinstance(payload, dict):
        return "Invalid JSON payload"

    if not partial or "title" in payload:
        title = payload.get("title")
        if not isinstance(title, str) or not title.strip():
            return "Title is required"

    for key in ("due_date", "tag", "notes"):
        if key in payload and payload[key] is not None and not isinstance(payload[key], str):
            return f"{key} must be text"

    if "due_date" in payload and payload["due_date"]:
        try:
            datetime.strptime(payload["due_date"], "%Y-%m-%d")
        except ValueError:
            return "due_date must use YYYY-MM-DD format"

    if "sort_order" in payload and not isinstance(payload["sort_order"], int):
        return "sort_order must be an integer"

    return None


def clean_optional(value):
    if value is None:
        return ""
    return value.strip()


def get_columns():
    return [
        {"id": "backlog", "label": "Backlog"},
        {"id": "todo", "label": "To Do"},
        {"id": "in_progress", "label": "In Progress"},
        {"id": "done", "label": "Done"},
    ]


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


app = create_app()


if __name__ == "__main__":
    app.run(debug=True, port=5000)
