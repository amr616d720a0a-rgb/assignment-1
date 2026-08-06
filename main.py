from fastapi import FastAPI

app = FastAPI()

tasks = [
    {"id": 1, "title": "Learn FastAPI", "done": False},
    {"id": 2, "title": "Build a task API", "done": False},
    {"id": 3, "title": "Ship it", "done": True},
]

@app.get("/tasks")
def list_tasks():
  return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    # TODO(human): find the task whose id matches task_id and return it.
    # If no task matches, respond 404 with JSON {"error": "Task <id> not found"}.
    # Never return an empty 200 — the status code must say "missing".
    pass


@app.get("/health")
def health():
  return {"status":"ok"}
