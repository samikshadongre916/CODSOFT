# Contact Management System API

A RESTful Contact Management System built using **FastAPI**, **SQLAlchemy**, and **SQLite**. It allows registered users to securely manage their personal contacts through authenticated API endpoints.

## Features

- User registration and login.
- JWT-based authentication.
- Password hashing for secure password storage.
- Create, retrieve, update, and delete contacts.
- User-specific contact management.
- Search contacts by relevant fields.
- Sort and paginate contact records.
- Input validation using Pydantic.
- Database relationship between users and contacts.
- Unique phone numbers and email addresses per user.
- Automatic database migrations using Alembic.
- Interactive API documentation using Swagger UI.

## Tech Stack

- **Backend:** Python, FastAPI
- **Database:** SQLite
- **ORM:** SQLAlchemy
- **Validation:** Pydantic
- **Authentication:** JWT
- **Password Hashing:** pwdlib
- **Database Migrations:** Alembic
- **Testing:** Pytest

## Project Structure

```text
Task-2_Contact_Management_System/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── auth.py
│
├── routers/
│   ├── auth.py
│   └── contact.py
│
├── tests/
│   └── test_contacts.py
│
├── migrations/
│   ├── versions/
│   └── env.py
│
├── alembic.ini
├── requirements.txt
└── README.md
```

## Project Setup

### 1. Clone the repository

```powershell
git clone <repository-url>
cd Task-2_Contact_Management_System
```

### 2. Create and activate virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Generate and set secret key

Generate a secure key:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Copy the generated key and set it:

```powershell
$env:SECRET_KEY = "paste-generated-key-here"
```

### 5. Apply database migrations

```powershell
python -m alembic upgrade head
```

### 6. Run the application

```powershell
uvicorn main:app --reload
```

## API Documentation

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## Run Tests

```powershell
python -m pytest -v
```

## Authentication

The API uses JWT Bearer Token authentication.

1. Register a user.
2. Login using registered credentials.
3. Receive an access token.
4. Authorize requests using the Bearer token.
5. Access protected contact endpoints.

Each authenticated user can access and manage only their own contacts.

## Security and Data Integrity

- Passwords are stored as hashes rather than plain text.
- Protected endpoints require valid JWT authentication.
- Users cannot access or modify another user's contacts.
- Database constraints enforce contact uniqueness per user.
- Input data is validated before processing.
