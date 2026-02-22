from pydantic import BaseModel
from datetime import datetime


class Task(BaseModel):
    title: str

class UpdateTask(Task):
    completed: bool

class OutPutTask(Task):
    id: int
    created_time: datetime
    changed_time: datetime
    completed: bool = False
