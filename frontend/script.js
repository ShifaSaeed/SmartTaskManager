
const API_URL = "http://localhost:5000/api/tasks";

const taskInput = document.getElementById("taskInput");
const addTaskBtn = document.getElementById("addTaskBtn");
const taskList = document.getElementById("taskList");

async function displayTasks() {
    try {
        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error("Unable to fetch tasks");
        }

        const tasks = await response.json();

        taskList.innerHTML = "";

        if (tasks.length === 0) {
            taskList.innerHTML =
                '<p class="empty">No tasks yet. Add your first task!</p>';
            return;
        }

        tasks.forEach(task => {
            const item = document.createElement("div");
            item.className = "task-item";

            const name = document.createElement("span");
            name.textContent = task.title;

            const deleteBtn = document.createElement("button");
            deleteBtn.textContent = "Delete";

            deleteBtn.addEventListener("click", () => {
                deleteTask(task.id);
            });

            item.appendChild(name);
            item.appendChild(deleteBtn);
            taskList.appendChild(item);
        });

    } catch (error) {
        console.error(error);
        taskList.textContent = "Backend connection failed!";
    }
}

async function addTask() {
    const title = taskInput.value.trim();

    if (!title) {
        alert("Please enter a task!");
        return;
    }

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ title: title })
        });

        if (!response.ok) {
            throw new Error("Task could not be added");
        }

        taskInput.value = "";
        await displayTasks();

    } catch (error) {
        alert("Backend connection failed!");
        console.error(error);
    }
}

async function deleteTask(id) {
    try {
        const response = await fetch(`${API_URL}/${id}`, {
            method: "DELETE"
        });

        if (!response.ok) {
            throw new Error("Task could not be deleted");
        }

        await displayTasks();

    } catch (error) {
        alert("Unable to delete task!");
        console.error(error);
    }
}

addTaskBtn.addEventListener("click", addTask);

taskInput.addEventListener("keydown", event => {
    if (event.key === "Enter") {
        addTask();
    }
});

displayTasks();
