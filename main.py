from fastapi import FastAPI
from database import engine, SessionLocal
from models import Base, Task

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Database Connected"}

@app.post("/tasks")
def create_task(title: str):
    db = SessionLocal()

    new_task = Task(title=title)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {
        "id": new_task.id,
        "title": new_task.title
    }