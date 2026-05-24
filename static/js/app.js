const columns = ["backlog", "todo", "in_progress", "done"];
let tasks = [];
let draggedTaskId = null;

document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".add-task").forEach((button) => {
    button.addEventListener("click", () => showCreateForm(button.dataset.status));
  });
  document.getElementById("search-input").addEventListener("input", renderBoard);
  document.getElementById("tag-filter").addEventListener("input", renderBoard);
  document.getElementById("clear-filters").addEventListener("click", clearFilters);
  document.getElementById("close-popover").addEventListener("click", hideNotesPopover);
  document.addEventListener("click", handleOutsidePopoverClick);
  setupDropZones();
  loadTasks();
});

async function loadTasks() {
  const response = await fetch("/api/tasks");
  const data = await response.json();
  tasks = data.tasks;
  renderBoard();
}

function renderBoard() {
  const visibleTasks = getFilteredTasks();
  columns.forEach((status) => {
    const list = document.getElementById(`list-${status}`);
    list.innerHTML = "";
    const columnTasks = visibleTasks
      .filter((task) => task.status === status)
      .sort((a, b) => a.sort_order - b.sort_order || a.id - b.id);

    if (columnTasks.length === 0) {
      list.appendChild(createEmptyState());
    } else {
      columnTasks.forEach((task) => list.appendChild(createTaskCard(task)));
    }
    document.getElementById(`count-${status}`).textContent = columnTasks.length;
  });
  renderDashboard(visibleTasks);
}

function createTaskCard(task) {
  const template = document.getElementById("task-card-template");
  const card = template.content.firstElementChild.cloneNode(true);
  card.dataset.id = task.id;
  card.classList.add(dateClass(task));
  card.querySelector(".task-title").textContent = task.title;
  card.querySelector(".task-due").textContent = task.due_date || "No due date";
  card.querySelector(".task-tag").textContent = task.tag || "No tag";

  card.addEventListener("click", (event) => {
    if (event.target.closest("button") || event.target.closest("form")) {
      return;
    }
    showNotesPopover(task, card);
  });
  card.addEventListener("dragstart", () => {
    draggedTaskId = task.id;
    card.classList.add("dragging");
  });
  card.addEventListener("dragend", () => {
    draggedTaskId = null;
    card.classList.remove("dragging");
  });

  card.querySelector(".edit-task").addEventListener("click", () => showEditForm(card, task));
  card.querySelector(".delete-task").addEventListener("click", () => deleteTask(task.id));
  return card;
}

function showCreateForm(status) {
  const list = document.getElementById(`list-${status}`);
  const existing = list.querySelector(".create-form");
  if (existing) {
    existing.remove();
  }
  const form = document.getElementById("create-form-template").content.firstElementChild.cloneNode(true);
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const submitButton = form.querySelector("button[type='submit']");
    setButtonBusy(submitButton, "Adding...");
    const payload = formPayload(form);
    payload.status = status;
    try {
      await fetch("/api/tasks", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      await loadTasks();
    } finally {
      resetButton(submitButton);
    }
  });
  form.querySelector(".cancel-create").addEventListener("click", () => form.remove());
  list.prepend(form);
  form.querySelector("input[name='title']").focus();
}

function showEditForm(card, task) {
  hideNotesPopover();
  const view = card.querySelector(".task-view");
  const form = card.querySelector(".edit-form");
  form.title.value = task.title;
  form.due_date.value = task.due_date;
  form.tag.value = task.tag;
  form.notes.value = task.notes;
  view.hidden = true;
  form.hidden = false;
  form.onsubmit = async (event) => {
    event.preventDefault();
    const submitButton = form.querySelector("button[type='submit']");
    setButtonBusy(submitButton, "Saving...");
    try {
      await fetch(`/api/tasks/${task.id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(formPayload(form)),
      });
      await loadTasks();
    } finally {
      resetButton(submitButton);
    }
  };
  form.querySelector(".cancel-edit").onclick = () => {
    form.hidden = true;
    view.hidden = false;
  };
}

async function deleteTask(id) {
  const card = document.querySelector(`.task-card[data-id="${id}"]`);
  const button = card?.querySelector(".delete-task");
  setButtonBusy(button, "Deleting...");
  try {
    await fetch(`/api/tasks/${id}`, { method: "DELETE" });
    await loadTasks();
  } finally {
    resetButton(button);
  }
}

function setupDropZones() {
  document.querySelectorAll(".task-list").forEach((list) => {
    list.addEventListener("dragover", (event) => {
      event.preventDefault();
      list.classList.add("drag-over");
      list.querySelector(".empty-state")?.remove();
      const afterElement = getDragAfterElement(list, event.clientY);
      const dragging = document.querySelector(".dragging");
      if (!dragging) {
        return;
      }
      if (afterElement == null) {
        list.appendChild(dragging);
      } else {
        list.insertBefore(dragging, afterElement);
      }
    });
    list.addEventListener("dragleave", () => list.classList.remove("drag-over"));
    list.addEventListener("drop", () => {
      list.classList.remove("drag-over");
      if (draggedTaskId == null) {
        return;
      }
      const reordered = collectBoardOrder();
      applyOrderToLocalTasks(reordered);
      renderEmptyStatesFromDom();
      renderColumnCountsFromDom();
      renderDashboard(getFilteredTasks());
      persistBoardOrder(reordered).catch(() => loadTasks());
    });
  });
}

function getDragAfterElement(container, y) {
  const cards = [...container.querySelectorAll(".task-card:not(.dragging)")];
  return cards.reduce(
    (closest, child) => {
      const box = child.getBoundingClientRect();
      const offset = y - box.top - box.height / 2;
      if (offset < 0 && offset > closest.offset) {
        return { offset, element: child };
      }
      return closest;
    },
    { offset: Number.NEGATIVE_INFINITY, element: null },
  ).element;
}

function collectBoardOrder() {
  const reordered = [];
  columns.forEach((status) => {
    document.querySelectorAll(`#list-${status} .task-card`).forEach((card, index) => {
      reordered.push({ id: Number(card.dataset.id), status, sort_order: index });
    });
  });
  return reordered;
}

function applyOrderToLocalTasks(reordered) {
  const byId = new Map(reordered.map((task) => [task.id, task]));
  tasks = tasks.map((task) => {
    const update = byId.get(task.id);
    return update ? { ...task, status: update.status, sort_order: update.sort_order } : task;
  });
}

function renderColumnCountsFromDom() {
  columns.forEach((status) => {
    const count = document.querySelectorAll(`#list-${status} .task-card`).length;
    document.getElementById(`count-${status}`).textContent = count;
  });
}

function renderEmptyStatesFromDom() {
  columns.forEach((status) => {
    const list = document.getElementById(`list-${status}`);
    const hasCards = list.querySelector(".task-card");
    const hasForm = list.querySelector(".create-form");
    list.querySelectorAll(".empty-state").forEach((empty) => empty.remove());
    if (!hasCards && !hasForm) {
      list.appendChild(createEmptyState());
    }
  });
}

function createEmptyState() {
  const empty = document.createElement("div");
  empty.className = "empty-state";
  empty.textContent = "No tasks";
  return empty;
}

async function persistBoardOrder(reordered = collectBoardOrder()) {
  await fetch("/api/tasks/reorder", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ tasks: reordered }),
  });
}

function formPayload(form) {
  const data = new FormData(form);
  return {
    title: data.get("title"),
    due_date: data.get("due_date"),
    tag: data.get("tag"),
    notes: data.get("notes"),
  };
}

function getFilteredTasks() {
  const search = document.getElementById("search-input").value.trim().toLowerCase();
  const tag = document.getElementById("tag-filter").value.trim().toLowerCase();
  return tasks.filter((task) => {
    const matchesSearch =
      !search ||
      task.title.toLowerCase().includes(search) ||
      task.notes.toLowerCase().includes(search);
    const matchesTag = !tag || task.tag.toLowerCase().includes(tag);
    return matchesSearch && matchesTag;
  });
}

function clearFilters() {
  document.getElementById("search-input").value = "";
  document.getElementById("tag-filter").value = "";
  renderBoard();
}

function renderDashboard(visibleTasks) {
  document.getElementById("metric-total").textContent = visibleTasks.length;
  document.getElementById("metric-overdue").textContent = visibleTasks.filter(isOverdue).length;
  document.getElementById("metric-today").textContent = visibleTasks.filter(isDueToday).length;
  columns.forEach((status) => {
    document.getElementById(`metric-${status}`).textContent = visibleTasks.filter((task) => task.status === status).length;
  });
}

function dateClass(task) {
  if (isOverdue(task)) {
    return "overdue";
  }
  if (isDueToday(task)) {
    return "due-today";
  }
  return "neutral";
}

function todayString() {
  const now = new Date();
  const year = now.getFullYear();
  const month = String(now.getMonth() + 1).padStart(2, "0");
  const day = String(now.getDate()).padStart(2, "0");
  return `${year}-${month}-${day}`;
}

function isOverdue(task) {
  return task.due_date && task.due_date < todayString() && task.status !== "done";
}

function isDueToday(task) {
  return task.due_date && task.due_date === todayString() && task.status !== "done";
}

function showNotesPopover(task, card) {
  const popover = document.getElementById("notes-popover");
  const content = document.getElementById("notes-content");
  content.textContent = task.notes || "No notes";
  const rect = card.getBoundingClientRect();
  popover.style.left = `${Math.min(rect.left, window.innerWidth - 340)}px`;
  popover.style.top = `${Math.min(rect.bottom + 8, window.innerHeight - 140)}px`;
  popover.hidden = false;
}

function hideNotesPopover() {
  document.getElementById("notes-popover").hidden = true;
}

function handleOutsidePopoverClick(event) {
  const popover = document.getElementById("notes-popover");
  if (popover.hidden) {
    return;
  }
  if (!event.target.closest(".notes-popover") && !event.target.closest(".task-card")) {
    hideNotesPopover();
  }
}

function setButtonBusy(button, label) {
  if (!button) {
    return;
  }
  button.dataset.defaultText = button.textContent;
  button.textContent = label;
  button.disabled = true;
}

function resetButton(button) {
  if (!button) {
    return;
  }
  button.textContent = button.dataset.defaultText || button.textContent;
  button.disabled = false;
  delete button.dataset.defaultText;
}

window.kanbanTest = {
  dateClass,
  getFilteredTasks,
  isDueToday,
  isOverdue,
};
