const API_URL = "http://127.0.0.1:8000";

async function fetchTodos() {
    try {
        const response = await fetch(`${API_URL}/todos`);
        const todos = await response.json();

        const list = document.getElementById("todoList");
        list.innerHTML = "";

        if (!Array.isArray(todos)) {
            console.error("API did not return array:", todos);
            return;
        }

        todos.forEach(todo => {
            const li = document.createElement("li");

            li.innerHTML = `
                <span>${todo.title}</span>
                <div class="actions">
                    <button class="edit-btn" onclick="editTodo(${todo.id})">Edit</button>
                    <button class="delete-btn" onclick="deleteTodo(${todo.id})">Delete</button>
                </div>
            `;

            list.appendChild(li);
        });

    } catch (error) {
        console.error("Error fetching todos:", error);
    }
}

async function addTodo() {
    const input = document.getElementById("todoInput");
    const title = input.value.trim();

    if (!title) return;

    await fetch(`${API_URL}/todos`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title })
    });

    input.value = "";
    fetchTodos();
}

async function editTodo(id) {
    const newTitle = prompt("Enter new title:");

    if (!newTitle) return;

    await fetch(`${API_URL}/todos/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title: newTitle })
    });

    fetchTodos();
}

async function deleteTodo(id) {
    await fetch(`${API_URL}/todos/${id}`, {
        method: "DELETE"
    });

    fetchTodos();
}

fetchTodos();