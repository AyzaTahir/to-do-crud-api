from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
app=FastAPI()

tasks = [
    {"id": 1, "title": "Example one", "done": False},
    {"id": 2, "title": "Example two", "done": False},
    {"id": 3, "title": "Example three", "done": True},
]
class TaskCreate(BaseModel):
    title: str
    
class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None
    
@app.post("/tasks", status_code=201)
def create_task(new_task: TaskCreate):
    """Create a new task."""
    if new_task.title.strip() == "":
        raise HTTPException(status_code=400, detail="task title cannot be empty")

    task_id = max(task["id"] for task in tasks) + 1 if tasks else 1
    task = {"id": task_id, "title": new_task.title, "done": False}
    tasks.append(task)
    return task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, update: TaskUpdate):
    """Update an existing task."""
    for task in tasks:
        if task["id"] == task_id:
            if update.title is not None:
                task["title"] =update.title
            if update.done is not None:
                task["done"] = update.done
            return task
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found") 


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    """Delete an existing task."""
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
     
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found") 
    

@app.get("/")
def get_api_info():
     return {
    "name": "Task API",        
    "version": "1.0",          
    "endpoints": ["/tasks"]    
}
     
@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/tasks")
def get_tasks():
    """Return the full list of tasks."""
    return tasks