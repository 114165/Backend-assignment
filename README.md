 Task API

A simple CRUD API for managing tasks built using FastAPI.

 Project Description

This project is a RESTful API that allows users to manage tasks.
It provides endpoints to create, read, update, and delete tasks.

 Features

* Create a new task
* Get all tasks
* Get a single task by ID
* Update existing tasks
* Delete tasks
* Interactive Swagger API documentation

 Technologies Used

* Python
* FastAPI
* Uvicorn

 Project Structure


Backend-Assignment/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
![Swagger UI](swagger.png)

 Installation
 1. Clone Repository


git clone <your-github-repository-url>
 2. Go to Project Folder


cd Backend-Assignment
 3. Create Virtual Environment


python -m venv venv


 4. Activate Virtual Environment

Windows:


venv\Scripts\activate


 5. Install Dependencies


pip install -r requirements.txt


 Run Application

Start FastAPI server:


uvicorn main:app --reload


Server will run at:


http://127.0.0.1:8000


 API Documentation

Swagger UI:


http://127.0.0.1:8000/docs


 API Endpoints

| Method | Endpoint           | Description     |
| ------ | ------------------ | --------------- |
| GET    | `/`                | Welcome message |
| GET    | `/tasks`           | Get all tasks   |
| GET    | `/tasks/{task_id}` | Get task by ID  |
| POST   | `/tasks`           | Create new task |
| PUT    | `/tasks/{task_id}` | Update task     |
| DELETE | `/tasks/{task_id}` | Delete task     |

 Example Task

json
{
  "id": 1,
  "title": "Learn FastAPI",
  "completed": false
}

Task API with SQLite

Project Overview

This project is a simple CRUD (Create, Read, Update, Delete) API built using FastAPI. The API allows users to create, view, update, and delete tasks. Unlike the previous version that stored tasks in memory, this version stores data in a SQLite database, so tasks remain available even after restarting the server.

Technologies Used

Python
FastAPI
SQLite
sqlite3
Uvicorn

Why SQLite?

SQLite was chosen because it is lightweight, easy to use, and does not require a separate database server. The database is stored in a single file, making it ideal for small backend applications and learning database concepts.

Database File

The database file is automatically created when the application runs for the first time.

Database file:
tasks.db

How to Run

1. Clone the repository.

2. Install dependencies.

pip install -r requirements.txt

3. Start the server.

python -m uvicorn main:app --reload

4. Open Swagger documentation.

http://127.0.0.1:8000/docs

API Endpoints

GET /tasks

GET /tasks/{id}

POST /tasks

PUT /tasks/{id}

DELETE /tasks/{id}

Example SQL Query

SELECT * FROM tasks;

Database Viewer Screenshot

![Database Viewer](<Database.png>)

Features

SQLite database integration

Automatic database creation

Automatic table creation

Sample tasks inserted only on first run

Full CRUD operations

Data persists after server restart

Swagger UI documentation