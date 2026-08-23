from fastapi import FastAPI

from app.database.database import engine, Base
from app.models.task import Task
from app.routers.tasks import router as task_router
from app.routers.auth import router as auth_router
from app.routers.categories import router as category_router
from app.routers.expenses import router as expense_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="TaskFlow API",
    description="Task and Expense Management REST API",
    version="1.0.0"
)

app.include_router(category_router)
app.include_router(task_router)
app.include_router(auth_router)
app.include_router(expense_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to TaskFlow API"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


