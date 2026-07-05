# Student Management System API

FastAPI + SQLAlchemy + SQLite CRUD API.

## Setup

```bash
pip install fastapi uvicorn sqlalchemy "pydantic[email]"
```

## Run

```bash
uvicorn main:app --reload
```

Docs available at: http://127.0.0.1:8000/docs

## Endpoints

| Method | Path                     | Description          |
|--------|--------------------------|-----------------------|
| POST   | /create-student/         | Create a student     |
| GET    | /students-all/           | List all students     |
| GET    | /student/{id}            | Get one student       |
| PUT    | /update-students/{id}    | Update a student      |
| DELETE | /delete-students/{id}    | Delete a student      |

## Notes

- `students.db` (SQLite) is created automatically on first run.
- Email must be unique; age must be a positive integer — both enforced.
- Duplicate emails and invalid ages return clear error messages (400 / 422).
