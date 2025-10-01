from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from db import SessionLocal
import crud, schemas
from logging_setup import logger

app = FastAPI(title='Task Manager API', version='1.0')

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/tasks", response_model=schemas.TaskResponse)
def create_tasks(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    logger.info('Creating tasks: %s', task.title)
    return crud.create_task(db, task)

@app.get("/tasks", response_model=list[schemas.TaskResponse])
def read_tasks(db: Session = Depends(get_db)):
    return crud.get_task(db)

@app.get("/tasks/{task_id}", response_model=schemas.TaskResponse)
def read_single_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail='Task not found')
    return task

@app.put("/tasks/{task_id}", response_model=schemas.TaskResponse)
def update_task(task_id: int, task: schemas.TaskUpdate, db: Session = Depends(get_db)):
    updated = crud.update_task(task_id, db, task)
    if not updated:
        raise HTTPException(status_code=404, detail='Task not found')
    return updated

@app.delete("/tasks/{task_id}", response_model=schemas.TaskResponse)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    delete = crud.delete_task(db, task_id)
    if not delete:
        raise HTTPException(status_code=404, detail='Task not found')
    return delete


