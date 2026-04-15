from fastapi import APIRouter, HTTPException

from app.schemas import UserCreate, UserOut
from app.repositories.users import create_user, get_user_by_email

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserOut)
def api_create_user(payload: UserCreate):
    return create_user(payload.email, payload.name)


@router.get("/by-email", response_model=UserOut)
def api_get_user_by_email(email: str):
    user = get_user_by_email(email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user