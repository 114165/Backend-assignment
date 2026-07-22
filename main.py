from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3


app = FastAPI(
    title="Task API",
    version="1.0",
    description="A simple CRUD API for managing tasks"
)


# =========================
# Request Models
# =========================

class TaskCreate(BaseModel):
    title: str
    description: str = ""


class TaskUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None

    # =========================
# SQLite Database
# =========================

conn = sqlite3.connect("tasks.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    completed BOOLEAN NOT NULL
)
""")

conn.commit()


# =========================
# In-memory Database
# =========================

tasks = [
    {
        "id": 1,
        "title": "Learn FastAPI",
        "description" : "Build first API",
        "completed": False
    },
    {
        "id": 2,
        "title": "Learn Docker",
        "description": "Run application in container",
        "completed": False
    },
    {
        "id": 3,
        "title": "Create Project",
        "description": "Complete backend assignment",
        "completed": True
    }
]
cursor.execute("SELECT COUNT(*) FROM tasks")
count = cursor.fetchone()[0]

if count == 0:
    for task in tasks:
        cursor.execute(
            """
            INSERT INTO tasks (title, description, completed)
            VALUES (?, ?, ?)
            """,
            (
                task["title"],
                task["description"],
                task["completed"]
            )
        )

    conn.commit()


# =========================
# Stage 1: Root & Health
# =========================

@app.get(
    "/",
    summary="API Information",
    description="Returns basic information about the Task API."
)
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": [
            "/tasks"
        ]
    }


@app.get(
    "/health",
    summary="Health Check",
    description="Checks whether the API server is running."
)
def health():
    return {
        "status": "ok"
    }


# =========================
# Stage 2: Read Operations
# =========================

@app.get(
    "/tasks",
    summary="Get all tasks",
    description="Returns a list of all available tasks."
)
def get_tasks():

    cursor.execute("""
    SELECT id, title, description, completed
    FROM tasks
    """)

    rows = cursor.fetchall()

    tasks = []

    for row in rows:
        tasks.append({
            "id": row[0],
            "title": row[1],
            "description": row[2],
            "completed": bool(row[3])
        })

    return tasks


@app.get(
    "/tasks/{task_id}",
    summary="Get task by ID",
    description="Returns a single task using its ID. Returns 404 if task is not found."
)
def get_task(task_id: int):

    cursor.execute(
        """
        SELECT id, title, description, completed
        FROM tasks
        WHERE id = ?
        """,
        (task_id,)
    )

    row = cursor.fetchone()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {
        "id": row[0],
        "title": row[1],
        "description": row[2],
        "completed": bool(row[3])
    }

# =========================
# Stage 3: Create Operation
# =========================
@app.post(
    "/tasks",
    status_code=201,
    summary="Create a new task",
    description="Creates a new task. Title is required and cannot be empty."
)
def create_task(task: TaskCreate):

    if task.title.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Title cannot be empty"
        )

    cursor.execute(
        """
        INSERT INTO tasks (title, description, completed)
        VALUES (?, ?, ?)
        """,
        (
            task.title,
            task.description,
            False
        )
    )

    conn.commit()

    task_id = cursor.lastrowid

    return {
        "id": task_id,
        "title": task.title,
        "description": task.description,
        "completed": False
    }


# =========================
# Stage 4: Update Operation
# =========================

@app.put(
    "/tasks/{task_id}",
    summary="Update a task",
    description="Updates task title or completion status. Returns 404 if task does not exist."
)
def update_task(task_id: int, updated_task: TaskUpdate):

    cursor.execute(
        "SELECT id, title, description, completed FROM tasks WHERE id = ?",
        (task_id,)
    )

    row = cursor.fetchone()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    title = row[1]
    description = row[2]
    completed = bool(row[3])

    if updated_task.title is not None:
        if updated_task.title.strip() == "":
            raise HTTPException(
                status_code=400,
                detail="Title cannot be empty"
            )
        title = updated_task.title

    if updated_task.completed is not None:
        completed = updated_task.completed

    cursor.execute(
        """
        UPDATE tasks
        SET title = ?, completed = ?
        WHERE id = ?
        """,
        (
            title,
            completed,
            task_id
        )
    )

    conn.commit()

    return {
        "id": task_id,
        "title": title,
        "description": description,
        "completed": completed
    }


# =========================
# Stage 4: Delete Operation
# =========================
@app.delete(
    "/tasks/{task_id}",
    status_code=204,
    summary="Delete a task",
    description="Deletes a task from the database. Returns 404 if task does not exist."
)
def delete_task(task_id: int):

    cursor.execute(
        "SELECT id FROM tasks WHERE id = ?",
        (task_id,)
    )

    if cursor.fetchone() is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()