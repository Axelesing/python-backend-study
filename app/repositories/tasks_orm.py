from sqlalchemy import select

from app.models import Project, Task
from app.orm_db import SessionLocal


def create_project_orm(user_id: int, title: str):
    with SessionLocal() as session:
        project = Project(user_id=user_id, title=title)
        session.add(project)
        session.commit()
        session.refresh(project)
        return project


def create_task_orm(project_id: int, title: str, status: str):
    with SessionLocal() as session:
        task = Task(project_id=project_id, title=title, status=status)
        session.add(task)
        session.commit()
        session.refresh(task)
        return task


def get_task_by_id_orm(task_id: int):
    with SessionLocal() as session:
        return session.get(Task, task_id)


def list_tasks_by_project_orm(project_id: int):
    with SessionLocal() as session:
        stmt = (
            select(Task)
            .where(Task.project_id == project_id)
            .order_by(Task.id.desc())
        )
        return list(session.scalars(stmt))