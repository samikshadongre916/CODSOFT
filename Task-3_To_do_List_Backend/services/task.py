
from sqlalchemy.orm import Session

from models import Task
from schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, task: TaskCreate, owner_id: int):

    new_task = Task(
        title=task.title,
        description=task.description,
        owner_id=owner_id,
        due_date=task.due_date,
        priority=task.priority,
        category=task.category
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


def get_tasks(
    db: Session,
    owner_id: int,
    is_completed: bool | None = None
):

    query = db.query(Task).filter(
        Task.owner_id == owner_id
    )

    if is_completed is not None:
        query = query.filter(
            Task.is_completed == is_completed
        )

    return query.all()


def get_task(db: Session, task_id: int, owner_id: int):

    return db.query(Task).filter(
        Task.id == task_id,
        Task.owner_id == owner_id
    ).first()

def update_task(db: Session, task: Task, task_data: TaskUpdate):

    update_data = task_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():

        if key in ("title", "priority") and value is None:
            continue
        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    return task


def delete_task(db: Session, task: Task):

    db.delete(task)
    db.commit()

    return True
