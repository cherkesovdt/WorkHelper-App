# tasks.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..database import get_db

router = APIRouter()

@router.get("/", response_model=List[schemas.TaskResponse])
def get_all_tasks(db: Session = Depends(get_db)):
    """
    Retrieve all tasks from the database.
    """
    return db.query(models.Task).all()

@router.get("/my/{user_id}", response_model=List[schemas.TaskResponse])
def get_my_tasks(user_id: int, db: Session = Depends(get_db)):
    """
    Retrieve tasks assigned to a specific user.
    """
    tasks = db.query(models.Task).filter(models.Task.assignee_id == user_id).all()
    return tasks

@router.get("/exchange/", response_model=List[schemas.TaskResponse])
def get_exchange_tasks(db: Session = Depends(get_db)):
    """
    Retrieve tasks that are available on the task exchange (no assignee).
    """
    tasks = db.query(models.Task).filter(models.Task.assignee_id == None).all()
    return tasks

@router.post("/", response_model=schemas.TaskResponse)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    """
    Create a new task.
    """
    db_task = models.Task(**task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@router.put("/{task_id}", response_model=schemas.TaskResponse)
def update_task_status(task_id: int, task_update: schemas.TaskUpdate, db: Session = Depends(get_db)):
    """
    Update the status, assignee, or rating of a task.
    """
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    if task_update.status:
        db_task.status = task_update.status
    if task_update.assignee_id:
        db_task.assignee_id = task_update.assignee_id
    if task_update.rating:
        db_task.rating = task_update.rating
        # Update user earnings here based on task rating and complexity
        # Example: earnings = rating * complexity * 10
        if db_task.assignee_id:
            db_user = db.query(models.User).filter(models.User.id == db_task.assignee_id).first()
            if db_user:
                db_user.earnings += db_task.rating * db_task.complexity * 10

    db.commit()
    db.refresh(db_task)
    return db_task
