#!/usr/bin/env python3
"""
Full-Stack To-Do List App — by Shakil Khan
-------------------------------------------
Backend : Python + Flask + SQLite (REST API)
Frontend: HTML + CSS + JavaScript (served by Flask)

Run:  pip install -r requirements.txt && python app.py
Open: http://127.0.0.1:5000
"""
import sqlite3

from flask import Flask, jsonify, request

app = Flask(__name__)
DB = "todo.db"


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS tasks (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   title TEXT NOT NULL,
                   done INTEGER NOT NULL DEFAULT 0,
                   created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
               )"""
        )


# ---------------- REST API ----------------

@app.route("/api/tasks", methods=["GET"])
def list_tasks():
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
    return jsonify([dict(row) for row in rows])


@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json(force=True)
    title = (data.get("title") or "").strip()
    if not title:
        return jsonify({"error": "Title is required"}), 400
    with get_db() as conn:
        cur = conn.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
        task_id = cur.lastrowid
    return jsonify({"id": task_id, "title": title, "done": 0}), 201


@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def toggle_task(task_id):
    with get_db() as conn:
        row = conn.execute("SELECT done FROM tasks WHERE id = ?", (task_id,)).fetchone()
        if row is None:
            return jsonify({"error": "Task not found"}), 404
        new_done = 0 if row["done"] else 1
        conn.execute("UPDATE tasks SET done = ? WHERE id = ?", (new_done, task_id))
    return jsonify({"id": task_id, "done": new_done})


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    with get_db() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    return jsonify({"deleted": task_id})


# ---------------- Frontend ----------------

@app.route("/")
def index():
    return INDEX_HTML


INDEX_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>To-Do List — Shakil Khan</title>
<style>
  * { box-sizing: border-box; font-family: 'Segoe UI', Arial, sans-serif; }
  body { margin:0; min-height:100vh; display:flex; justify-content:center;
         background:linear-gradient(135deg,#0f172a,#1e3a8a); padding:40px 16px; }
  .card { width:100%; max-width:520px; background:#fff; border-radius:16px;
          padding:28px; box-shadow:0 20px 50px rgba(0,0,0,.35); height:fit-content; }
  h1 { margin:0 0 4px; color:#0f172a; }
  .sub { color:#64748b; margin:0 0 20px; font-size:14px; }
  .row { display:flex; gap:8px; }
  input { flex:1; padding:12px; border:2px solid #e2e8f0; border-radius:10px; font-size:15px; }
  input:focus { outline:none; border-color:#2563eb; }
  button.add { background:#2563eb; color:#fff; border:none; padding:12px 20px;
               border-radius:10px; font-size:15px; cursor:pointer; }
  button.add:hover { background:#1d4ed8; }
  ul { list-style:none; padding:0; margin:20px 0 0; }
  li { display:flex; align-items:center; gap:10px; padding:12px;
       border:1px solid #e2e8f0; border-radius:10px; margin-bottom:8px; }
  li span { flex:1; }
  li.done span { text-decoration:line-through; color:#94a3b8; }
  .del { background:#fee2e2; color:#dc2626; border:none; border-radius:8px;
         padding:6px 10px; cursor:pointer; }
  .empty { text-align:center; color:#94a3b8; padding:20px 0; }
</style>
</head>
<body>
<div class="card">
  <h1>📝 To-Do List</h1>
  <p class="sub">Full-stack app by Shakil Khan — Flask + SQLite + JavaScript</p>
  <div class="row">
    <input id="title" placeholder="New task likho..." onkeydown="if(event.key==='Enter')addTask()">
    <button class="add" onclick="addTask()">Add</button>
  </div>
  <ul id="list"></ul>
</div>
<script>
async function loadTasks() {
  const tasks = await (await fetch('/api/tasks')).json();
  const list = document.getElementById('list');
  list.innerHTML = tasks.length ? '' : '<li class="empty">No tasks yet. Add one!</li>';
  for (const t of tasks) {
    const li = document.createElement('li');
    if (t.done) li.className = 'done';
    li.innerHTML = `<input type="checkbox" ${t.done ? 'checked' : ''}
                      onchange="toggleTask(${t.id})">
                    <span></span>
                    <button class="del" onclick="deleteTask(${t.id})">Delete</button>`;
    li.querySelector('span').textContent = t.title;
    list.appendChild(li);
  }
}
async function addTask() {
  const input = document.getElementById('title');
  if (!input.value.trim()) return;
  await fetch('/api/tasks', { method:'POST',
    headers:{'Content-Type':'application/json'},
    body: JSON.stringify({ title: input.value }) });
  input.value = '';
  loadTasks();
}
async function toggleTask(id) {
  await fetch('/api/tasks/' + id, { method:'PUT' });
  loadTasks();
}
async function deleteTask(id) {
  await fetch('/api/tasks/' + id, { method:'DELETE' });
  loadTasks();
}
loadTasks();
</script>
</body>
</html>"""


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
