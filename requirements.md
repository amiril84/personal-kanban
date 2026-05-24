Great. Based on your 20 answers, here is the consolidated requirement for your simple Kanban task management web app.

# Simple Kanban Board Web App Requirements

## 1. App Purpose

A simple personal Kanban board web app for managing mixed tasks such as personal tasks, project work, learning, client work, and general to-dos.

The app is intended for **single-user personal use only**.

---

## 2. User Access

The app does **not require authentication**.

No login, registration, user roles, or password protection are needed for now.

The app will be run locally on your laptop and accessed from the browser.

Example:

```text
http://localhost:5000
```

---

## 3. Kanban Columns

The board should have four default columns:

```text
Backlog → To Do → In Progress → Done
```

Tasks can be moved between columns using **drag and drop**.

The order of tasks inside each column matters. Tasks higher in the column are treated as more important.

---

## 4. Task Card Fields

Each task should have these fields:

```text
Title
Due date
Category / tag
Notes
Status / column
Sort order
Created date
Updated date
```

Visible by default on the task card:

```text
Title
Due date
Tag
Edit button
Delete button
```

Hidden by default:

```text
Notes
```

The notes should appear only when the task card is clicked, similar to an **Excel cell comment/popover**.

---

## 5. Task Creation

Each column should have a **+ Add Task** button.

When clicked, the user can add a task directly into that column.

The task creation form should include:

```text
Title
Due date
Category / tag
Notes
```

---

## 6. Task Editing

Each task card should have an **Edit** button.

When clicked, the task should support **inline editing**, without opening a separate full page.

Editable fields:

```text
Title
Due date
Category / tag
Notes
```

---

## 7. Task Deletion

Each task card should have a **Delete** button.

Deletion is **permanent immediately**.

No confirmation popup is required.

---

## 8. Search and Filtering

The app should support:

```text
Search by task title
Search by task notes
Filter by category / tag
```

Tags are free text.

Example tags:

```text
Work
Client
Learning
Personal
Admin
```

---

## 9. Due Date Indicators

The app should visually highlight:

```text
Overdue tasks
Tasks due today
```

Example behavior:

```text
Overdue task: stronger warning style
Due today: lighter reminder style
Future task: normal style
```

---

## 10. Dashboard Summary

A simple dashboard summary should appear above the Kanban board.

It should show:

```text
Total tasks
Overdue tasks
Tasks due today
Number of tasks in Backlog
Number of tasks in To Do
Number of tasks in In Progress
Number of tasks in Done
```

---

## 11. Technical Stack

Recommended stack:

```text
Frontend: HTML, CSS, plain JavaScript
Backend: Python Flask
Database: SQLite
Hosting: Local laptop
Authentication: None
```

---

## 12. Database

Use SQLite as the local database.

Suggested table: `tasks`

Suggested fields:

```text
id
title
due_date
tag
notes
status
sort_order
created_at
updated_at
```

Possible values for `status`:

```text
backlog
todo
in_progress
done
```

---

## 13. Out of Scope for Now

These features are not needed for the first version:

```text
Login/authentication
Multiple users
Priority field
Recurring tasks
Export/import
Dark mode
Cloud hosting
File upload
Notifications
Comments history
Advanced reporting
```

---

## 14. First Version Scope

The first version should focus on:

```text
Create tasks
View tasks in Kanban columns
Drag and drop tasks between columns
Reorder tasks within columns
Edit tasks inline
Delete tasks immediately
Show notes as popover/comment
Search tasks
Filter by tag
Highlight overdue and due today tasks
Show dashboard summary
Save all data in SQLite
Run locally using Flask
```
