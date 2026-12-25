
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.task import TaskCreate, TaskUpdate, TaskOut
from app.crud import task as crud_task
from app.models.task import Task

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)



@router.post("/", response_model=TaskOut)
def create_task(
    task: TaskCreate,
    user_id: int,
    db: Session = Depends(get_db)
):
    return crud_task.create_task(db, task, user_id)


@router.get("/", response_model=list[TaskOut])
def read_tasks(
    user_id: int,
    db: Session = Depends(get_db)
):
    return crud_task.get_tasks(db, user_id)


# FILTER : filtrer les tâches par statut
@router.get("/status/{status}", response_model=list[TaskOut])
def filter_tasks(
    status: str,
    user_id: int,
    db: Session = Depends(get_db)
):
    if status not in ["pending", "in_progress", "completed"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid status"
        )

    return crud_task.get_tasks_by_status(db, user_id, status)



@router.get("/{id}", response_model=TaskOut)
def read_task(
    id: int,
    db: Session = Depends(get_db)
):
    db_task = db.query(Task).filter(Task.id == id).first()

    if db_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return db_task


@router.put("/{id}", response_model=TaskOut)
def update_task(
    id: int,
    task: TaskUpdate,
    db: Session = Depends(get_db)
):
    db_task = db.query(Task).filter(Task.id == id).first()

    if db_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    update_data = task.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_task, key, value)

    db.commit()
    db.refresh(db_task)

    return db_task



@router.delete("/{id}")
def delete_task(
    id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    db_task = crud_task.delete_task(db, id, user_id)

    if db_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {"message": "Task deleted successfully"}
