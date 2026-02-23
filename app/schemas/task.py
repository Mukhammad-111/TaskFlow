from pydantic import BaseModel, Field


class CreateTask(BaseModel):
    title: str


class CreateTaskResponse(BaseModel):
    id: int
    title: str
    is_done: bool


class UpdateTask(CreateTask):
    is_done: bool


class UpdateTaskResponse(CreateTaskResponse):
    pass