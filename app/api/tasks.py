from fastapi import APIRouter, HTTPException

from app.schemas import (
    ProjectCreate,
    ProjectOut,
    TaskCreate,
    TaskOut,
    TaskStatusUpdate,
    UserTaskOut,
)
from app.repositories.tasks import (
    create_project,
    create_task,
    get_task_by_id,
    list_tasks_by_user,
    update_task_status,
)

router = APIRouter(tags=["tasks"])


@router.post("/projects", response_model=ProjectOut)
def api_create_project(payload: ProjectCreate):
    return create_project(payload.user_id, payload.title)


@router.post("/tasks", response_model=TaskOut)
def api_create_task(payload: TaskCreate):
    return create_task(payload.project_id, payload.title, payload.status)


@router.get("/tasks/{task_id}", response_model=TaskOut)
def api_get_task(task_id: int):
    task = get_task_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.get("/users/{user_id}/tasks", response_model=list[UserTaskOut])
def api_list_tasks(user_id: int, status: str | None = None):
    tasks = list_tasks_by_user(user_id)
    if status is not None:
        tasks = [task for task in tasks if task["status"] == status]
    return tasks


@router.patch("/tasks/{task_id}/status", response_model=TaskOut)
def api_update_task_status(task_id: int, payload: TaskStatusUpdate):
    task = update_task_status(task_id, payload.status)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task