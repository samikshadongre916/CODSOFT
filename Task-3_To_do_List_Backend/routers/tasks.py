from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session

from database import get_db
from models import Task, User
from schemas.task import TaskCreate, TaskUpdate, TaskResponse
from services import task as task_service
from routers.auth import get_current_user


router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.post(
    "/",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return task_service.create_task(
        db=db,
        task=task,
        owner_id=current_user.id
    )


@router.get("/", response_model=list[TaskResponse])
def get_all_tasks(
    is_completed: bool | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return task_service.get_tasks(
        db=db,
        owner_id=current_user.id,
        is_completed=is_completed
    )



@router.get("/{task_id}", response_model=TaskResponse)
def get_single_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    task = task_service.get_task(
        db=db,
        task_id=task_id,
        owner_id=current_user.id
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@router.put("/{task_id}", response_model=TaskResponse)
def update_existing_task(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    task = task_service.get_task(
        db=db,
        task_id=task_id,
        owner_id=current_user.id
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task_service.update_task(
        db=db,
        task=task,
        task_data=task_data
    )

@router.delete("/{task_id}", status_code=status.HTTP_200_OK)
def delete_existing_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    task = task_service.get_task(
        db=db,
        task_id=task_id,
        owner_id=current_user.id
    )

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task_service.delete_task(
     db=db,
     task=task
    )

    return {
    "message": "Task deleted successfully"
}

