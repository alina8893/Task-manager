from sqlalchemy.orm import Session

from app.models.task import Task


def create_task(db: Session, task, user_id: int):

    db_task = Task(
        title=task.title,
        description=task.description,
        user_id=user_id
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task


def get_tasks(db: Session, user_id: int):

    return db.query(Task).filter(
        Task.user_id == user_id
    ).all()


def get_task(db: Session, task_id: int, user_id: int):

    return db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user_id
    ).first()


# UPDATE
def update_task(db: Session, task_id: int, user_id: int, task_update):

    db_task = get_task(db, task_id, user_id)

    if db_task:
        update_data = task_update.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(db_task, key, value)

        db.commit()
        db.refresh(db_task)

    return db_task



def delete_task(db: Session, task_id: int, user_id: int):

    db_task = get_task(db, task_id, user_id)

    if db_task:
        db.delete(db_task)
        db.commit()

    return db_task


def get_tasks_by_status(db: Session, user_id: int, status: str):

    return db.query(Task).filter(
        Task.user_id == user_id,
        Task.status == status
    ).all()
