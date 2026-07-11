from fastapi import FastAPI
tasks=[]
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello, World!"}

@app.post("/tasks")
def create_task(title: str):
    tasks.append(title)
    return {"message": "Task created successfully","task": title}

@app.get("/tasks")
def get_tasks():
    return {"tasks": tasks}
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id < 0 or task_id >= len(tasks):
        return {"error": "Task not found"}

    deleted_task = tasks.pop(task_id)

    return {
        "message": "Task deleted successfully",
        "task": deleted_task
    }
@app.put("/tasks/{task_id}")
def update_task(task_id: int, title: str):
    if task_id < 0 or task_id >= len(tasks):
        return {"error": "Task not found"}

    tasks[task_id] = title
    return {
        "message": "Task updated successfully",
        "task": title
    }