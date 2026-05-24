from datetime import date, timedelta


def test_notes_saved_and_returned_but_not_visible_by_default(client):
    client.post(
        "/api/tasks",
        json={
            "title": "Note task",
            "notes": "Hidden popover text",
            "status": "backlog",
        },
    )
    tasks = client.get("/api/tasks").get_json()["tasks"]
    assert tasks[0]["notes"] == "Hidden popover text"

    html = client.get("/").data.decode()
    assert "Hidden popover text" not in html
    assert "notes-popover" in html


def test_search_filter_data_is_returned_for_frontend(client):
    client.post("/api/tasks", json={"title": "Learn Flask", "notes": "Read docs", "tag": "Learning"})
    client.post("/api/tasks", json={"title": "Invoice", "notes": "Client follow-up", "tag": "Client"})
    tasks = client.get("/api/tasks").get_json()["tasks"]

    title_matches = [task for task in tasks if "learn" in task["title"].lower()]
    notes_matches = [task for task in tasks if "follow-up" in task["notes"].lower()]
    tag_matches = [task for task in tasks if task["tag"] == "Client"]

    assert len(title_matches) == 1
    assert len(notes_matches) == 1
    assert len(tag_matches) == 1
    assert len(tasks) == 2


def test_dashboard_counts_and_due_date_classification_data(client):
    yesterday = (date.today() - timedelta(days=1)).isoformat()
    today = date.today().isoformat()
    tomorrow = (date.today() + timedelta(days=1)).isoformat()

    client.post("/api/tasks", json={"title": "Late", "due_date": yesterday, "status": "todo"})
    client.post("/api/tasks", json={"title": "Now", "due_date": today, "status": "in_progress"})
    client.post("/api/tasks", json={"title": "Later", "due_date": tomorrow, "status": "done"})
    tasks = client.get("/api/tasks").get_json()["tasks"]

    overdue = [task for task in tasks if task["due_date"] < today and task["status"] != "done"]
    due_today = [task for task in tasks if task["due_date"] == today and task["status"] != "done"]
    counts = {status: len([task for task in tasks if task["status"] == status]) for status in ("backlog", "todo", "in_progress", "done")}

    assert len(tasks) == 3
    assert len(overdue) == 1
    assert len(due_today) == 1
    assert counts["todo"] == 1
    assert counts["in_progress"] == 1
    assert counts["done"] == 1


def test_many_tasks_api_response_is_stable(client):
    for index in range(40):
        client.post("/api/tasks", json={"title": f"Task {index}", "status": "backlog"})

    response = client.get("/api/tasks")
    assert response.status_code == 200
    assert len(response.get_json()["tasks"]) == 40
