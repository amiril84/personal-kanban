def test_page_contains_task_controls_and_dashboard(client):
    html = client.get("/").data.decode()
    assert 'id="search-input"' in html
    assert 'id="tag-filter"' in html
    assert 'id="dashboard"' in html
    assert html.count("+ Add Task") == 4
    for metric in ("total", "overdue", "today", "backlog", "todo", "in_progress", "done"):
        assert f'id="metric-{metric}"' in html


def test_javascript_contains_drag_drop_search_filter_and_dashboard_logic(client):
    js = client.get("/static/js/app.js").data.decode()
    for expected in (
        "dragstart",
        "dragover",
        "persistBoardOrder",
        "collectBoardOrder",
        "applyOrderToLocalTasks",
        "renderColumnCountsFromDom",
        "renderEmptyStatesFromDom",
        "getFilteredTasks",
        "renderDashboard",
        "isOverdue",
        "isDueToday",
        "showNotesPopover",
    ):
        assert expected in js


def test_styles_include_responsive_and_due_date_indicators(client):
    css = client.get("/static/css/styles.css").data.decode()
    assert "[hidden]" in css
    assert "display: none !important" in css
    assert ".task-card.overdue" in css
    assert ".task-card.due-today" in css
    assert "@media (max-width: 1000px)" in css
    assert "@media (max-width: 620px)" in css
