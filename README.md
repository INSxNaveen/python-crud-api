# Employee Management REST API

A beginner-friendly REST API built with Flask, SQLAlchemy ORM, and MySQL.

## Features
- Create, read, update, and delete employees
- Input validation and duplicate-email protection
- Pagination for employee listing
- Health-check endpoint
- SQLite-based automated tests

## Tech stack
Python 3.9+, Flask, Flask-SQLAlchemy, SQLAlchemy, PyMySQL, python-dotenv, pytest.

## Project structure
```
app/
  models/employee.py
  routes/employee_routes.py
  __init__.py
tests/
  conftest.py
  test_employees.py
config.py
run.py
requirements.txt
.env.example
```

## Setup (Windows)
1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install dependencies: `pip install -r requirements.txt`
3. Create a MySQL database:
   ```sql
   CREATE DATABASE employee_db;
   ```
4. Copy `.env.example` to `.env` and set your MySQL username/password:
   ```env
   DATABASE_URL=mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/employee_db
   ```
5. Initialize tables and start the server:
   ```powershell
   flask --app run.py init-db
   python run.py
   ```

API base URL: `http://127.0.0.1:5000`

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/health | Health check |
| POST | /api/employees | Create employee |
| GET | /api/employees | List employees (supports page, per_page) |
| GET | /api/employees/{id} | Get one employee |
| PUT | /api/employees/{id} | Replace employee fields |
| PATCH | /api/employees/{id} | Update selected fields |
| DELETE | /api/employees/{id} | Delete employee |

### Example request
```json
{
  "name": "Aarav Sharma",
  "email": "aarav@example.com",
  "department": "IT",
  "salary": 45000
}
```

## Run tests
Tests use an in-memory SQLite database and do not require MySQL:
```powershell
pytest -v
```

## Notes
- Do not commit your real `.env` file or database credentials.
- `PUT` requires all employee fields; `PATCH` accepts only fields to change.
- This repository is a learning project; run the test suite and configure your own database before deployment.
