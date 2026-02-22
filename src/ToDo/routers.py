from fastapi import APIRouter, HTTPException
from .tasks import tasks
from .schemas import Task, OutPutTask, UpdateTask
from .functions import reindex_tasks
from datetime import datetime

toDoApp = APIRouter()

@toDoApp.get("/")
async def get_books():
    return tasks

@toDoApp.get("/{taskNumber}", response_model=OutPutTask)
async def get_specific_book(taskNumber: int) -> dict:
    for task in tasks[:]:
        if task["id"] == taskNumber:
            return task
    raise HTTPException(status_code=404, detail="The task could not found! ")

@toDoApp.post("/", response_model=OutPutTask)
async def add_new_task(task_data: Task) -> dict:
    if len(task_data.title) < 3:
        raise HTTPException(status_code=400, detail="The title needs to be more than 2 charachter! ")
    
    now = datetime.now()
    new_book_data = {
        **task_data.model_dump(),
        "id": len(tasks) + 1,
        "created_time": now,
        "changed_time": now,
        "completed": False
    }

    tasks.append(new_book_data)
    return new_book_data

@toDoApp.patch("/{taskNumber}", response_model=OutPutTask)
async def update_task(taskNumber: int, new_data: UpdateTask) -> dict:
    if len(new_data.title) < 3:
        raise HTTPException(status_code=400, detail="The title needs to be more than 2 charachter! ")

    for task in tasks:
        if task["id"] == taskNumber:
            task["title"] = new_data.title
            task["changed_time"] = datetime.now()
            task["completed"] = new_data.completed
            return task
        
    raise HTTPException(status_code=404, detail="The task could not found! ")


@toDoApp.delete("/{taskNumber}", status_code=204)
async def delete_task(taskNumber: int):
    for task in tasks:
        if task["id"] == taskNumber:
            tasks.remove(task)

            tasks[:] = reindex_tasks(tasks, task["id"])
            return

    raise HTTPException(status_code=404, detail="The task could not found!")