# Simple Kanban Board

A simple local Kanban task management web app for personal use. It helps manage mixed tasks such as personal to-dos, project work, learning, client work, and admin items from a browser.

The app runs locally with Flask, stores tasks in SQLite, and does not require authentication.

## Features

- Four default columns: Backlog, To Do, In Progress, and Done
- Create tasks directly inside any column
- Inline task editing
- Immediate task deletion
- Snappy drag and drop between columns with optimistic UI updates
- Reorder tasks within a column
- Notes hidden by default and shown in a popover when clicking a card
- Search by task title and notes
- Filter by tag
- Overdue and due-today visual indicators
- Dashboard summary with task totals and column counts
- Responsive polished light-mode interface
- Local SQLite persistence

## Tech Stack

- Python
- Flask
- SQLite
- HTML
- CSS
- Plain JavaScript
- Pytest

## Project Structure

```text
.
|-- app.py                         # Flask app, API routes, SQLite setup, and task data access
|-- requirements.txt               # Python dependencies needed to run and test the app
|-- RUNNING.md                     # Short local setup and run guide
|-- progress.md                    # Implementation progress log by phase
|-- templates/
|   `-- index.html                 # Main Kanban board page rendered by Flask
|-- static/
|   |-- css/
|   |   `-- styles.css             # App layout, card styling, responsive rules, and due-date indicators
|   `-- js/
|       `-- app.js                 # Frontend task rendering, CRUD actions, drag/drop, search, filters, and dashboard updates
`-- tests/
    |-- conftest.py                # Shared pytest fixtures for the Flask test app and client
    |-- test_api.py                # API tests for task CRUD, validation, status changes, and ordering
    |-- test_database.py           # SQLite schema and empty database tests
    |-- test_features.py           # Feature tests for notes, filtering data, dashboard counts, and many-task responses
    |-- test_foundation.py         # App import, home route, static files, and base board structure tests
    `-- test_frontend_contract.py  # Frontend contract tests for required controls, CSS, and JavaScript behavior hooks
```

## Getting Started

1. Clone the repository.

```powershell
git clone <your-repo-url>
cd kanban-board
```

2. Create a virtual environment.

```powershell
python -m venv .venv
```

3. Activate the virtual environment.

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies.

```powershell
pip install -r requirements.txt
```

5. Run the app.

```powershell
python app.py
```

6. Open the app in your browser.

```text
http://127.0.0.1:5000
```

Do not open `templates/index.html` directly. The app needs Flask running so the API, database, CSS, and JavaScript routes work correctly.

## Running Tests

```powershell
python -m pytest
```

## Database

The app uses SQLite. A local database file named `kanban.db` is created automatically when the Flask app starts.

The main table is `tasks`, with fields for title, due date, tag, notes, status, sort order, created date, and updated date.

## Usage Notes

- This is a single-user local app.
- No login or authentication is included.
- Task deletion is immediate and permanent.
- Click a task card to view its notes popover.
- Use the Edit button to update title, due date, tag, and notes.
- Tasks higher in a column are treated as higher priority.
- Drag and drop updates the visible board immediately, then saves the new order in the background.

## Screenshots

Screenshots can be added here after the app UI is captured.

## Roadmap

Possible future additions:

- Authentication
- Multi-user support
- Import and export
- Dark mode
- Notifications
- Cloud deployment
- Recurring tasks
- Advanced reporting

## License

Add your chosen license.
