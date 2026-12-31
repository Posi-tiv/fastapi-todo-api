# FastAPI To Do API

A REST API built with Python, FastAPI, and SQLite that allows users to create, view, update, and delete tasks.

## Features

- Add new tasks
- View all saved tasks
- Update existing tasks
- Delete tasks using their IDs
- Save tasks permanently with SQLite
- Handle missing tasks with a 404 response
- Explore endpoints through interactive API documentation

## Technologies Used

- Python
- FastAPI
- SQLite
- Uvicorn
- Pydantic

## Project Structure

```text
fastapi-todo-api/
├── api.py
├── database.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository.
2. Open the project folder in your terminal.
3. Install the dependencies.

```bash
python -m pip install -r requirements.txt
```

## Run the API

```bash
python -m uvicorn api:app --reload
```

On Windows, you can use `py` in place of `python`.

Open the interactive documentation at

http://127.0.0.1:8000/docs

The SQLite database is created automatically when the application starts.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | View all tasks |
| POST | `/tasks` | Create a task |
| PATCH | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Example Request

Send a POST request to `/tasks` with the following JSON.

```json
{
  "task": "Study Python"
}
```

Example response

```json
{
  "message": "Task added: Study Python"
}
```

## What I Learned

- Building REST APIs with FastAPI
- Handling HTTP requests and responses
- Creating endpoints using decorators
- Validating request data with Pydantic
- Connecting Python to SQLite
- Performing CRUD operations
- Handling errors with HTTP status codes

## Author

Built as part of my Python and backend development learning journey.
