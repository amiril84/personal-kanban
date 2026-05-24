from app import get_db


def test_tasks_table_exists(app):
    with app.app_context():
        row = get_db().execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'tasks'"
        ).fetchone()
        assert row is not None


def test_tasks_schema_contains_required_columns(app):
    with app.app_context():
        rows = get_db().execute("PRAGMA table_info(tasks)").fetchall()
        columns = {row["name"] for row in rows}
    assert {
        "id",
        "title",
        "due_date",
        "tag",
        "notes",
        "status",
        "sort_order",
        "created_at",
        "updated_at",
    }.issubset(columns)


def test_empty_task_list_can_be_retrieved(client):
    response = client.get("/api/tasks")
    assert response.status_code == 200
    assert response.get_json() == {"tasks": []}
