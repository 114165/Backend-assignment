# Task API

A simple CRUD API for managing tasks built using FastAPI.

## Project Description

This project is a RESTful API that allows users to manage tasks.
It provides endpoints to create, read, update, and delete tasks.

## Features

* Create a new task
* Get all tasks
* Get a single task by ID
* Update existing tasks
* Delete tasks
* Interactive Swagger API documentation

## Technologies Used

* Python
* FastAPI
* Uvicorn

## Project Structure

```
Backend-Assignment/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone Repository

```
git clone <your-github-repository-url>
```

### 2. Go to Project Folder

```
cd Backend-Assignment
```

### 3. Create Virtual Environment

```
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```
venv\Scripts\activate
```

### 5. Install Dependencies

```
pip install -r requirements.txt
```

## Run Application

Start FastAPI server:

```
uvicorn main:app --reload
```

Server will run at:

```
http://127.0.0.1:8000
```

## API Documentation

Swagger UI:

```
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint           | Description     |
| ------ | ------------------ | --------------- |
| GET    | `/`                | Welcome message |
| GET    | `/tasks`           | Get all tasks   |
| GET    | `/tasks/{task_id}` | Get task by ID  |
| POST   | `/tasks`           | Create new task |
| PUT    | `/tasks/{task_id}` | Update task     |
| DELETE | `/tasks/{task_id}` | Delete task     |

## Example Task

```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "completed": false
}

