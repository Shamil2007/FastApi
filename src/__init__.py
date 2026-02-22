from fastapi import FastAPI
from .ToDo.routers import toDoApp

app = FastAPI(
    title="ToDoList"
)

app.include_router(toDoApp, prefix="/tasks")

@app.get('/')
async def read_root():
    return {"message":"Hello World"}
