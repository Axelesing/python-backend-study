from pydantic import BaseModel


class UserCreate(BaseModel):
    email: str
    name: str


class UserOut(BaseModel):
    id: int
    email: str
    name: str
    is_active: bool


class ProjectCreate(BaseModel):
    user_id: int
    title: str


class ProjectOut(BaseModel):
    id: int
    user_id: int
    title: str


class TaskCreate(BaseModel):
    project_id: int
    title: str
    status: str


class TaskStatusUpdate(BaseModel):
    status: str


class TaskOut(BaseModel):
    id: int
    project_id: int
    title: str
    status: str


class UserTaskOut(BaseModel):
    id: int
    title: str
    status: str
    project_title: str