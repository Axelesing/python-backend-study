from sqlalchemy import select

from app.models import User
from app.orm_db import SessionLocal


def create_user_orm(email: str, name: str):
    with SessionLocal() as session:
        user = User(email=email, name=name, is_active=True)
        session.add(user)
        session.commit()
        session.refresh(user)
        return user


def get_user_by_email_orm(email: str):
    with SessionLocal() as session:
        stmt = select(User).where(User.email == email)
        return session.scalar(stmt)