# To-Do List Backend API

A RESTful backend application built with **Python and FastAPI** that allows users to securely manage their personal tasks.

Developed as part of the **CODSOFT Internship – Task 3**.

## Features

- User registration and login with JWT authentication
- Secure password hashing
- Create, view, update and delete tasks
- User-specific task access and authorization
- Task due dates, priorities and categories
- Mark tasks as completed or pending
- Filter tasks by completion status

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Alembic
- Pytest

## Project Structure

```text
Task-3_To_do_List_Backend/
│
├── routers/
│   ├── auth.py
│   └── tasks.py
│
├── schemas/
│   ├── user.py
│   └── task.py
│
├── services/
│   ├── auth.py
│   └── task.py
│
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_tasks.py
│
├── alembic/
│   └── versions/
│
├── main.py
├── database.py
├── models.py
├── requirements.txt
├── alembic.ini
└── README.md
```

## Installation & Setup

**1. Clone the repository**

```bash
git clone <repository-url>
```

**2. Navigate to the project directory**

```bash
cd Task-3_To_do_List_Backend
```

**3. Create and activate virtual environment**

```bash
python -m venv venv
venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Configure environment variables**

Create a `.env` file with the required JWT configuration.

**6. Apply database migrations**

```bash
alembic upgrade head
```

**7. Start the server**

```bash
uvicorn main:app --reload
```

##Security

- JWT-based authentication for protected endpoints

- Passwords stored using secure hashing

- User-specific task authorization

- Sensitive configuration managed through environment variables
