from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from database import get_tasks, remove_task, save_task, update_task

app = FastAPI()

class Task(BaseModel):
    task: str

@app.post("/tasks")
def add_task(task: Task):
    save_task(task.task)
    return {"message": f"Task added: {task.task}"}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    deleted = remove_task(task_id)
    
    if  deleted == 0:
        raise HTTPException(status_code=404, detail="Task not found, Try again")

    return {"message": f"Task deleted: {task_id}"}

@app.get("/tasks")
def view_tasks():
    return {"tasks": get_tasks()}

@app.patch("/tasks/{task_id}")
def edit_task(task_id: int, task: Task):
    updated = update_task(task_id, task.task)

    if updated == 0:
        raise HTTPException(status_code=404, detail="Task not found, Try again")

    return {"message": f"Task updated: {task_id}"}
