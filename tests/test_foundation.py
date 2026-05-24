from app import create_app


def test_app_can_be_imported():
    app = create_app({"TESTING": True})
    assert app is not None


def test_home_route_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Kanban Board" in response.data


def test_static_files_are_reachable(client):
    css = client.get("/static/css/styles.css")
    js = client.get("/static/js/app.js")
    assert css.status_code == 200
    assert js.status_code == 200
    assert b"kanban-column" in css.data
    assert b"loadTasks" in js.data


def test_home_page_contains_board_columns(client):
    response = client.get("/")
    html = response.data.decode()
    for status in ("backlog", "todo", "in_progress", "done"):
        assert f'data-status="{status}"' in html
