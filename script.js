async function loadTasks() {
    let response = await fetch('/tasks');
    let tasks = await response.json();
    let list = document.getElementById('taskList');
    list.innerHTML = '';
    tasks.forEach((task, index) => {
        let li = document.createElement('li');
        if (task.completed) li.classList.add('completed');

        let checkbox = document.createElement('input');
        checkbox.type = 'checkbox';
        checkbox.checked = task.completed;
        checkbox.onchange = () => toggleTask(index);

        let span = document.createElement('span');
        span.textContent = task.text;

        let btn = document.createElement('button');
        btn.textContent = 'Delete';
        btn.onclick = () => deleteTask(index);

        li.appendChild(checkbox);
        li.appendChild(span);
        li.appendChild(btn);
        list.appendChild(li);
    });
}

async function addTask() {
    let input = document.getElementById('taskInput');
    let taskText = input.value;
    if (taskText.trim()) {
        await fetch('/add', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({text: taskText, completed: false})
        });
        input.value = '';
        loadTasks();
    }
}

async function deleteTask(index) {
    await fetch(`/delete/${index}`, { method: 'DELETE' });
    loadTasks();
}

async function toggleTask(index) {
    await fetch(`/toggle/${index}`, { method: 'PUT' });
    loadTasks();
}

window.onload = loadTasks;
