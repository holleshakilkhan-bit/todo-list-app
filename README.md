# 📝 Full-Stack To-Do List App

A full-stack to-do list web app by [Shakil Khan](https://github.com/holleshakilkhan-bit) — built with **Python (Flask) + SQLite** on the backend and **HTML, CSS, JavaScript** on the frontend.

## ✨ Features

- ➕ Add tasks
- ✅ Mark tasks as done / undone
- 🗑️ Delete tasks
- 💾 Tasks saved permanently in SQLite database
- 🔌 REST API (JSON) — frontend talks to backend with `fetch()`
- 📱 Responsive, clean UI

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| API | REST (JSON) |

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks` | List all tasks |
| POST | `/api/tasks` | Add a task `{"title": "..."}` |
| PUT | `/api/tasks/<id>` | Toggle done/undone |
| DELETE | `/api/tasks/<id>` | Delete a task |

## 🚀 How to run

```bash
git clone https://github.com/holleshakilkhan-bit/todo-list-app.git
cd todo-list-app
pip install -r requirements.txt
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## 📁 Project Structure

```
todo-list-app/
├── app.py            # Flask backend + REST API + frontend
├── requirements.txt  # Flask
├── .gitignore
└── README.md
```

---

<p align="center">Made with ❤️ by <a href="https://github.com/holleshakilkhan-bit">Shakil Khan</a> · Jessore, Bangladesh 🇧🇩</p>
