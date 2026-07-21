# Task API

A small CRUD (Create, Read, Update, Delete) API for managing a to-do list, built with **FastAPI** as part of FlyRank's backend engineering track (W2 · A1). Data is stored in-memory (a Python list) — it resets whenever the server restarts. There's no database yet; that's next week's topic.

## How to run it

**Requirements:** Python 3.10+

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 2. Install dependencies
pip install fastapi uvicorn

# 3. Run the server
uvicorn main:app --reload --port 8001
```

The API will be running at `http://localhost:8001`. Interactive docs (Swagger UI) are available at `http://localhost:8001/docs`.

> **Note:** This project runs on port `8001` instead of the default `8000` due to a persistent port-binding issue on the development machine (port 8000 kept serving stale responses from an orphaned process, unrelated to the application code itself).

## Endpoints

| Method | Path              | Description                          | Success | Errors            |
|--------|-------------------|---------------------------------------|---------|--------------------|
| GET    | `/`               | API info (name, version, endpoints)  | 200     | —                  |
| GET    | `/health`         | Health check                         | 200     | —                  |
| GET    | `/tasks`          | List all tasks                       | 200     | —                  |
| GET    | `/tasks/{id}`     | Get a single task by id              | 200     | 404 if not found   |
| POST   | `/tasks`          | Create a new task                    | 201     | 400 if title empty |
| PUT    | `/tasks/{id}`     | Update a task's title and/or done    | 200     | 404 if not found   |
| DELETE | `/tasks/{id}`     | Delete a task                        | 204     | 404 if not found   |

## Example request

Creating a new task:

```
curl.exe -i -X POST http://localhost:8001/tasks -H "Content-Type: application/json" -d "@body.json"

HTTP/1.1 201 Created
date: Tue, 21 Jul 2026 14:44:29 GMT
server: uvicorn
content-length: 40
content-type: application/json

{"id":4,"title":"Buy milk","done":false}
```

## Swagger UI

The full CRUD cycle (create → read → update → delete), tested via Swagger's "Try it out":

![Swagger UI screenshot](swagger-screenshot.png)

## The mortality experiment

Since tasks are stored in a plain Python list (`in-memory`), they only exist while the server process is running. Restarting the server (or even just closing the terminal it's running in) wipes the list back to its 3 hardcoded starter tasks — anything created, updated, or deleted during that session is gone. This was observed directly during development: a task created via `POST` disappeared entirely after the terminal running `uvicorn` was accidentally closed. This is expected behavior for in-memory storage, not a bug — and it's the reason a real database is introduced in the next stage of this project.
