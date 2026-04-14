import psycopg
from psycopg.rows import dict_row

DB_URL = "postgresql://postgres:postgres@localhost:5432/aurum_demo"

def get_connection():
    return psycopg.connect(DB_URL, row_factory=dict_row)

def create_user(email: str, name: str):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO users (email, name)
                VALUES (%s, %s)
                ON CONFLICT (email) DO UPDATE
                SET name = EXCLUDED.name
                RETURNING id, email, name, is_active
                """,
                (email, name),
            )
            return cur.fetchone()

def get_user_by_email(email: str):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, email, name, is_active
                FROM users
                WHERE email = %s
                """,
                (email,),
            )
            return cur.fetchone()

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
                RETURNING id, title, status
                """,
                (status, task_id),
            )
            return cur.fetchone()

if __name__ == "__main__":
    user = create_user("lead@example.com", "Team Lead")
    print("USER:", user)

    project = create_project(user["id"], "Aurum API")
    print("PROJECT:", project)

    task = create_task(project["id"], "Connect psycopg", "todo")
    print("TASK:", task)

    print("TASKS:", list_tasks_by_user(user["id"]))

    updated = update_task_status(task["id"], "done")
    print("UPDATED:", updated)

    found_user = get_user_by_email("lead@example.com")
    print("FOUND USER:", found_user)