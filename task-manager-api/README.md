# Task Manager REST API

Simple REST API for task management built with FastAPI.

## Features
- ✅ Create, Read, Update, Delete tasks
- ✅ RESTful design
- ✅ Auto-generated API documentation (Swagger)
- ✅ Input validation with Pydantic

## Tech Stack
- Python 3.9+
- FastAPI
- Uvicorn (ASGI server)

## Installation
```bash
pip install -r requirements.txt
```

## Running
```bash
uvicorn main:app --reload
```

API available at: `http://localhost:8000`
API docs (Swagger): `http://localhost:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API info |
| GET | `/tasks` | Get all tasks |
| POST | `/tasks` | Create new task |
| GET | `/tasks/{id}` | Get task by ID |
| PUT | `/tasks/{id}` | Update task |
| DELETE | `/tasks/{id}` | Delete task |

## Author
Fayzulla Saurov - [GitHub](https://github.com/luck9823)