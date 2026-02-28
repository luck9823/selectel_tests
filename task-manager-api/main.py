from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uuid

app = FastAPI(title="Task Manager API")

# In-memory storage
tasks_db = {}

class Task(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TaskResponse(Task):
    id: str

@app.get("/")
def root():
    return {"message": "Task Manager API", "version": "1.0"}

@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: Task):
    task_id = str(uuid.uuid4())
    tasks_db[task_id] = task.dict()
    return {"id": task_id, **task.dict()}

@app.get("/tasks", response_model=List[TaskResponse])
def get_all_tasks():
    return [{"id": task_id, **task_data}
            for task_id, task_data in tasks_db.items()]

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: str):
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"id": task_id, **tasks_db[task_id]}

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: str, task: Task):
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    tasks_db[task_id] = task.dict()
    return {"id": task_id, **task.dict()}

@app.delete("/tasks/{task_id}")
def delete_task(task_id: str):
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks_db[task_id]
    return {"message": "Task deleted successfully"}