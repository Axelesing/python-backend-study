from fastapi import FastAPI

from app.api.users import router as users_router
from app.api.tasks import router as tasks_router

app = FastAPI(title="Aurum Demo API")


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(users_router)
app.include_router(tasks_router)