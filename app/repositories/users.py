from app.db import get_connection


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