"""Tests for the to-do list API. Run: python -m pytest test_app.py"""
import app as todo

todo.init_db()
client = todo.app.test_client()

def test_home_page_loads():
    assert client.get("/").status_code == 200

def test_add_and_list_task():
    res = client.post("/api/tasks", json={"title": "Test task"})
    assert res.status_code in (200, 201)
    tasks = client.get("/api/tasks").get_json()
    assert any(t["title"] == "Test task" for t in tasks)
