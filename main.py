from fastapi import FastAPI
from models import Base, Task, User
from database import engine, SessionLocal

app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "API is working"}

@app.post("/tasks")
def create_task(title: str, user_id: int):
    db = SessionLocal()

    new_task = Task(title=title, user_id=user_id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {
        "id": new_task.id,
        "title": new_task.title,
        "user_id": new_task.user_id,
        "is_completed": new_task.is_completed
    }
@app.get("/tasks")
def get_tasks():
    db = SessionLocal()
    tasks = db.query(Task).all()

    return tasks


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    db = SessionLocal()

    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        return {"error": "Task not found"}

    db.delete(task)
    db.commit()

    return {"message": "Task deleted"}



@app.put("/tasks/{task_id}")
def update_task(task_id: int, title: str):
    db = SessionLocal()

    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        return {"error": "Task not found"}

    task.title = title
    db.commit()

    return {"message": "Task updated"}

@app.post("/users")
def create_user(username: str):
    db = SessionLocal()

    new_user = User(username=username)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"id": new_user.id, "username": new_user.username}

@app.put("/tasks/{task_id}/complete")
def complete_task(task_id: int):
    db = SessionLocal()

    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        return {"error": "Task not found"}

    task.is_completed = 1
    db.commit()

    return {"message": "Task completed"}

@app.get("/tasks/completed")
def get_completed_tasks():
    db = SessionLocal()

    tasks = db.query(Task).filter(Task.is_completed == 1).all()

    return tasks

@app.get("/tasks/not_completed")
def get_not_completed_tasks():
    db = SessionLocal()

    tasks = db.query(Task).filter(Task.is_completed == 0).all()

    return tasks

# python -m uvicorn main:app --reload


