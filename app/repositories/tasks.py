from app.db import get_connection


def create_project(user_id: int, title: str):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO projects (user_id, title)
                VALUES (%s, %s)
                RETURNING id, user_id, title
                """,
                (user_id, title),
            )
            return cur.fetchone()


def create_task(project_id: int, title: str, status: str):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO tasks (project_id, title, status)
                VALUES (%s, %s, %s)
                RETURNING id, project_id, title, status
                """,
                (project_id, title, status),
            )
            return cur.fetchone()


def get_task_by_id(task_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, project_id, title, status
                FROM tasks
                WHERE id = %s
                """,
                (task_id,),
            )
            return cur.fetchone()


def list_tasks_by_user(user_id: int):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT
                    tasks.id,
                    tasks.title,
                    tasks.status,
                    projects.title AS project_title
                FROM tasks
                JOIN projects ON tasks.project_id = projects.id
                WHERE projects.user_id = %s
                ORDER BY tasks.id DESC
                """,
                (user_id,),
            )
            return cur.fetchall()


def update_task_status(task_id: int, status: str):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                UPDATE tasks
                SET status = %s
                WHERE id = %s
                RETURNING id, project_id, title, status
                """,
                (status, task_id),
            )
            return cur.fetchone()