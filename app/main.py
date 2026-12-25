from fastapi import FastAPI

from app.database import engine, Base

from app.models import User, Task

from app.routers import user, task


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Personal Task Manager",
    description="API for managing personal tasks",
    version="1.0.0"
)


app.include_router(user.router)
app.include_router(task.router)


@app.get("/")
def root():
    return {
        "message": "Welcome to Personal Task Manager API"
    }
