# Kitchen System API

A REST API built with **Django REST Framework** for managing a kitchen team: employee login, employee management and automatically generated weekly task plans.

## Endpoints

| Method | URL | Who | Description |
|---|---|---|---|
| POST | `/api/login/` | anyone | Log in with an employee ID **or** a username, plus the password |
| GET | `/api/search/?query=<employee_id>` | logged-in users | Find an employee by ID |
| POST | `/api/add_employee/` | admins | Create an employee (`employee_id`, `username`, `password`) |
| DELETE | `/api/remove_employee/` | admins | Remove an employee (`employee_id`) |
| POST | `/api/generate_plan/` | admins | Create a 4-week plan with a task for every employee |
| GET | `/api/plan/` | admins | The whole plan grouped by week |
| GET | `/api/employees/` | admins | List all employees |
| GET | `/api/my_tasks/` | employees | The logged-in employee's tasks |
| PATCH | `/api/tasks/<id>/` | employees / admins | Mark a task as done (`{"done": true}`); admins can also change `description` and `week` |

Example:

```bash
curl -X POST http://127.0.0.1:8000/api/login/ \
     -H "Content-Type: application/json" \
     -d '{"identifier": "E001", "password": "secret"}'
```

## Tech stack

Python · Django · Django REST Framework · SQLite

## Project structure

```
KitchenSystem/   # project settings and root URLs
Login/           # Employee model, login and employee management endpoints
Tasks/           # Task model and plan generation
Plans/           # endpoints for viewing the plan and updating tasks
```

## Getting started

```bash
python -m venv venv
# Windows: venv\Scripts\activate   |   macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000/.

> For anything beyond local development, set the `DJANGO_SECRET_KEY` environment variable and `DJANGO_DEBUG=False`.

Passwords are stored with Django's password hashing; employees are linked one-to-one to Django users.
