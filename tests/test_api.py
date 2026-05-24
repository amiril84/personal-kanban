def create_task(client, **overrides):
    payload = {
        "title": "Write plan",
        "due_date": "2026-05-24",
        "tag": "Work",
        "notes": "Draft the implementation details",
        "status": "backlog",
    }
    payload.update(overrides)
    return client.post("/api/tasks", json=payload)


def test_create_and_get_task(client):
    created = create_task(client)
    assert created.status_code == 201
    task = created.get_json()["task"]
    assert task["title"] == "Write plan"

    response = client.get("/api/tasks")
    assert response.status_code == 200
    tasks = response.get_json()["tasks"]
    assert len(tasks) == 1
    assert tasks[0]["status"] == "backlog"


def test_update_task(client):
    task_id = create_task(client).get_json()["task"]["id"]
    response = client.put(
        f"/api/tasks/{task_id}",
        json={"title": "Updated", "due_date": "", "tag": "Admin", "notes": "New notes"},
    )
    assert response.status_code == 200
    task = response.get_json()["task"]
    assert task["title"] == "Updated"
    assert task["tag"] == "Admin"
    assert task["notes"] == "New notes"


def test_delete_task(client):
    task_id = create_task(client).get_json()["task"]["id"]
    response = client.delete(f"/api/tasks/{task_id}")
    assert response.status_code == 204
    assert client.get("/api/tasks").get_json()["tasks"] == []


def test_reorder_task_changes_status_and_order(client):
    first = create_task(client, title="First").get_json()["task"]
    second = create_task(client, title="Second").get_json()["task"]
    response = client.post(
        "/api/tasks/reorder",
        json={
            "tasks": [
                {"id": first["id"], "status": "todo", "sort_order": 1},
                {"id": second["id"], "status": "todo", "sort_order": 0},
            ]
        },
    )
    assert response.status_code == 200
    tasks = client.get("/api/tasks").get_json()["tasks"]
    assert [task["title"] for task in tasks] == ["Second", "First"]
    assert all(task["status"] == "todo" for task in tasks)


def test_missing_title_is_rejected(client):
    response = client.post("/api/tasks", json={"title": "   "})
    assert response.status_code == 400


def test_invalid_task_id_returns_error(client):
    response = client.put("/api/tasks/9999", json={"title": "Nope"})
    assert response.status_code == 404


def test_invalid_status_is_rejected(client):
    response = create_task(client, status="blocked")
    assert response.status_code == 400
