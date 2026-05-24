# High-Level Implementation Plan — Simple Kanban Board App

## Core Development Rule

For every phase:

1. Implement the phase.
2. Run automatic tests based on the acceptance criteria.
3. Fix any failed tests.
4. Once tests pass, summarize what was completed.
5. Create or update `progress.md`.
6. Inform the user before proceeding to the next phase.

The user does not need to perform manual testing after each phase.

---

## Phase 1 — Project Foundation

### Objective

Set up the basic Flask project structure with frontend, backend, database, and test folders.

### High-Level Steps

1. Create the project folder structure.
2. Add Flask app entry point.
3. Add HTML, CSS, and JavaScript files.
4. Add basic test setup using `pytest`.
5. Add `requirements.txt`.
6. Create initial `progress.md`.

### Acceptance Criteria

The phase is complete when:

1. The Flask app can run locally.
2. The home page loads successfully.
3. Static CSS and JavaScript files are connected.
4. `pytest` can run successfully.
5. `progress.md` exists and records Phase 1 completion.

### Automatic Test Instruction

Run automatic tests that verify:

- Flask app can be imported.
- Home route returns HTTP 200.
- Main HTML page loads.
- CSS and JavaScript files are reachable.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 1 completed:
- Project structure created
- Flask app initialized
- Basic frontend files connected
- Test environment configured
- Automatic tests passed
```

---

## Phase 2 — Database and Data Model

### Objective

Create the SQLite database and define the task data model.

### High-Level Steps

1. Create SQLite database configuration.
2. Create `tasks` table.
3. Define task fields:
   - title
   - due date
   - tag
   - notes
   - status
   - sort order
   - created date
   - updated date
4. Add database initialization logic.
5. Add tests for database creation and schema validation.

### Acceptance Criteria

The phase is complete when:

1. SQLite database can be created.
2. `tasks` table exists.
3. All required fields exist.
4. Empty database can be queried without error.
5. `progress.md` is updated.

### Automatic Test Instruction

Run automatic tests that verify:

- Database is created successfully.
- `tasks` table exists.
- Required columns exist.
- Empty task list can be retrieved.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 2 completed:
- SQLite database created
- tasks table defined
- Database initialization added
- Schema validation tests passed
```

---

## Phase 3 — Core Backend API

### Objective

Build backend API endpoints for creating, reading, updating, deleting, and reordering tasks.

### High-Level Steps

1. Create API endpoint to get all tasks.
2. Create API endpoint to add a new task.
3. Create API endpoint to update a task.
4. Create API endpoint to delete a task.
5. Create API endpoint to update task status and order.
6. Add backend validation.
7. Add automatic API tests.

### Acceptance Criteria

The phase is complete when:

1. Task can be created.
2. Task can be retrieved.
3. Task can be updated.
4. Task can be deleted permanently.
5. Task status can be changed.
6. Task order can be updated.
7. Invalid requests return proper error responses.
8. `progress.md` is updated.

### Automatic Test Instruction

Run automatic tests that verify:

- `GET` tasks works.
- `POST` task works.
- `PUT` task works.
- `DELETE` task works.
- Reorder task works.
- Missing title is rejected.
- Invalid task ID returns error.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 3 completed:
- Core task API completed
- Create/read/update/delete implemented
- Task status and ordering API implemented
- API validation added
- Automatic backend tests passed
```

---

## Phase 4 — Basic Kanban Board UI

### Objective

Display the Kanban board with four columns and show tasks from the database.

### High-Level Steps

1. Create four Kanban columns:
   - Backlog
   - To Do
   - In Progress
   - Done
2. Fetch tasks from backend API.
3. Render task cards in the correct column.
4. Show only key task information on each card:
   - title
   - due date
   - tag
   - edit button
   - delete button
5. Add basic clean light-mode styling.

### Acceptance Criteria

The phase is complete when:

1. Four Kanban columns are visible.
2. Tasks are loaded from the backend.
3. Tasks appear in the correct column.
4. Task cards show the required visible fields.
5. Notes are not shown by default.
6. `progress.md` is updated.

### Automatic Test Instruction

Run automatic tests that verify:

- Home page contains four Kanban columns.
- Frontend can fetch tasks from API.
- Tasks are returned with correct status.
- HTML structure contains required board elements.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 4 completed:
- Basic Kanban board UI created
- Four columns displayed
- Task cards rendered from backend data
- Clean light-mode layout added
- Automatic UI/backend integration tests passed
```

---

## Phase 5 — Task Creation, Editing, and Deletion from UI

### Objective

Allow the user to manage tasks directly from the Kanban board.

### High-Level Steps

1. Add `+ Add Task` button to each column.
2. Add inline task creation form.
3. Add inline edit behavior.
4. Connect edit form to backend update API.
5. Connect delete button to backend delete API.
6. Refresh the board after create, update, or delete.

### Acceptance Criteria

The phase is complete when:

1. User can add a task from any column.
2. New task appears in the correct column.
3. User can edit task title, due date, tag, and notes.
4. User can delete a task immediately.
5. Changes persist after refresh.
6. `progress.md` is updated.

### Automatic Test Instruction

Run automatic tests that verify:

- Task creation from UI-supported API works.
- Task update persists in database.
- Task delete removes task from database.
- Board data refreshes correctly after changes.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 5 completed:
- Add task UI implemented
- Inline edit implemented
- Immediate delete implemented
- Frontend connected to backend APIs
- Automatic task management tests passed
```

---

## Phase 6 — Notes Popover

### Objective

Show task notes only when the task card is clicked, similar to an Excel comment.

### High-Level Steps

1. Keep notes hidden by default.
2. Add click behavior to task card.
3. Show notes in a small popover.
4. Allow popover to close when user clicks outside or closes it.
5. Ensure updated notes appear correctly after editing.

### Acceptance Criteria

The phase is complete when:

1. Notes are not visible by default.
2. Notes appear when task card is clicked.
3. Notes disappear when closed or when clicking outside.
4. Notes content comes from the database.
5. `progress.md` is updated.

### Automatic Test Instruction

Run automatic tests that verify:

- Notes are saved in database.
- Notes are returned by API.
- Notes are not rendered as default visible card text.
- Notes are available for popover rendering.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 6 completed:
- Notes hidden by default
- Notes popover behavior added
- Popover connected to task data
- Automatic notes-related tests passed
```

---

## Phase 7 — Drag and Drop Movement

### Objective

Allow tasks to move between columns using drag and drop.

### High-Level Steps

1. Add drag-and-drop behavior to task cards.
2. Allow task movement between columns.
3. Update task status after movement.
4. Save new status to SQLite.
5. Refresh board state after drag and drop.

### Acceptance Criteria

The phase is complete when:

1. Task can be dragged from one column to another.
2. Task status updates correctly.
3. New status persists after page refresh.
4. Task movement works both forward and backward.
5. `progress.md` is updated.

### Automatic Test Instruction

Run automatic tests that verify:

- Reorder/status API accepts task movement.
- Task status changes correctly.
- Updated status persists in database.
- `GET` tasks returns task in new status.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 7 completed:
- Drag and drop between columns implemented
- Task status update connected to backend
- Movement persistence confirmed
- Automatic drag/drop backend tests passed
```

---

## Phase 8 — Task Reordering Within Columns

### Objective

Allow tasks to be reordered inside the same column, using position as priority.

### High-Level Steps

1. Enable dragging tasks up and down inside a column.
2. Update `sort_order` after reordering.
3. Save new order to SQLite.
4. Ensure task order is preserved after refresh.

### Acceptance Criteria

The phase is complete when:

1. Tasks can be reordered inside the same column.
2. Higher task position is saved as higher priority.
3. Order persists after page refresh.
4. API returns tasks in correct order.
5. `progress.md` is updated.

### Automatic Test Instruction

Run automatic tests that verify:

- `sort_order` can be updated.
- Multiple tasks in the same column are ordered correctly.
- Reordered task list persists in database.
- `GET` tasks returns correct order.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 8 completed:
- Reordering inside columns implemented
- sort_order persistence added
- Task priority through position supported
- Automatic ordering tests passed
```

---

## Phase 9 — Search and Tag Filtering

### Objective

Add search and filtering so the user can quickly find tasks.

### High-Level Steps

1. Add search input.
2. Search by task title.
3. Search by task notes.
4. Add tag filter.
5. Add clear filter option.
6. Ensure filtered results still display in Kanban format.

### Acceptance Criteria

The phase is complete when:

1. User can search by title.
2. User can search by notes.
3. User can filter by tag.
4. User can clear search and filters.
5. Board updates without losing task data.
6. `progress.md` is updated.

### Automatic Test Instruction

Run automatic tests that verify:

- Search matches task title.
- Search matches task notes.
- Tag filter matches correct tasks.
- Clear filter restores all tasks.
- Filtering does not modify stored data.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 9 completed:
- Search by title and notes added
- Tag filtering added
- Clear filter added
- Automatic search/filter tests passed
```

---

## Phase 10 — Due Date Indicators and Dashboard Summary

### Objective

Add visual task due-date indicators and dashboard summary metrics.

### High-Level Steps

1. Add overdue task indicator.
2. Add due-today task indicator.
3. Add neutral style for future or no due date.
4. Add dashboard summary.
5. Show total tasks.
6. Show overdue and due-today counts.
7. Show task count per column.

### Acceptance Criteria

The phase is complete when:

1. Overdue tasks are visually highlighted.
2. Due-today tasks are visually highlighted.
3. Future tasks use normal style.
4. Tasks without due date use neutral style.
5. Dashboard shows correct total task count.
6. Dashboard shows correct count per column.
7. Dashboard updates after task changes.
8. `progress.md` is updated.

### Automatic Test Instruction

Run automatic tests that verify:

- Date classification works correctly.
- Overdue count is correct.
- Due-today count is correct.
- Total task count is correct.
- Column task counts are correct.
- Dashboard values update after create, update, delete, or move.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 10 completed:
- Due date indicators added
- Dashboard summary added
- Task count calculations implemented
- Automatic dashboard/date tests passed
```

---

## Phase 11 — Responsive UI Polish

### Objective

Improve the app layout so it looks clean, professional, and usable on desktop and smaller screens.

### High-Level Steps

1. Improve spacing, typography, and card styling.
2. Polish column layout.
3. Make board responsive.
4. Ensure clean light mode only.
5. Test layout with no tasks and many tasks.

### Acceptance Criteria

The phase is complete when:

1. UI looks clean and readable.
2. Four-column layout works on desktop.
3. Smaller screens remain usable.
4. Empty board state looks acceptable.
5. Board with many tasks remains usable.
6. `progress.md` is updated.

### Automatic Test Instruction

Run automatic tests that verify:

- Page loads successfully.
- Required UI elements still exist.
- CSS file loads correctly.
- Empty task state does not break page.
- Many-task state does not break backend/API response.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 11 completed:
- UI styling polished
- Responsive layout improved
- Empty and many-task states handled
- Automatic UI stability tests passed
```

---

## Phase 12 — Final Regression and Local Run Guide

### Objective

Run full regression testing and prepare clear local usage instructions.

### High-Level Steps

1. Run all automatic tests.
2. Fix any failing test.
3. Review all completed features.
4. Create final local run guide.
5. Update `progress.md` with final project status.

### Acceptance Criteria

The phase is complete when:

1. All tests pass.
2. App can run locally.
3. Core features work end-to-end.
4. Local run guide exists.
5. `progress.md` contains full project completion summary.

### Automatic Test Instruction

Run full regression tests that verify:

- App starts correctly.
- Database works correctly.
- All API endpoints work.
- Task CRUD works.
- Drag/drop backend update works.
- Reordering works.
- Search/filter logic works.
- Dashboard logic works.
- Due date logic works.

### Progress Update Instruction

Update `progress.md` with:

```text
Phase 12 completed:
- Full regression test completed
- Local run guide created
- Final feature checklist verified
- Project marked complete
```

---

## Final Instruction for AI Coding Assistant

Use this operating rule throughout the project:

```text
After completing each phase:
1. Run automatic tests based on the acceptance criteria.
2. Fix all failed tests.
3. Summarize what was completed.
4. Create or update progress.md.
5. Inform the user that the phase is completed.
6. Clearly state the next phase before continuing.
```

The user does not need to perform manual testing after each phase.
