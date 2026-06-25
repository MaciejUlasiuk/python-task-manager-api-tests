const form = document.getElementById("task-form");
const titleInput = document.getElementById("task-title");
const statusInput = document.getElementById("task-status");
const list = document.getElementById("task-list");
const errorMessage = document.getElementById("error-message");
const filterButtons = document.querySelectorAll(".filter-button");

const tasks = [];
let activeFilter = "all";

function render() {
  list.innerHTML = "";
  const visibleTasks = tasks.filter((task) => {
    if (activeFilter === "all") {
      return true;
    }
    return task.status === activeFilter;
  });

  visibleTasks.forEach((task) => {
    const item = document.createElement("li");
    item.className = "task-card";
    item.dataset.status = task.status;
    item.innerHTML = `<strong>${task.title}</strong><span>${task.status}</span>`;
    list.appendChild(item);
  });
}

form.addEventListener("submit", (event) => {
  event.preventDefault();

  const title = titleInput.value.trim();
  if (!title) {
    errorMessage.hidden = false;
    return;
  }

  errorMessage.hidden = true;
  tasks.push({
    title,
    status: statusInput.value
  });
  titleInput.value = "";
  statusInput.value = "todo";
  render();
});

filterButtons.forEach((button) => {
  button.addEventListener("click", () => {
    filterButtons.forEach((entry) => entry.classList.remove("active"));
    button.classList.add("active");
    activeFilter = button.dataset.filter;
    render();
  });
});

render();

