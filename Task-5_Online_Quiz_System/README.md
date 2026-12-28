# Online Quiz System

A web-based Online Quiz System developed using Django and Django REST Framework as part of the CODSOFT Internship – Task 5.

The application allows administrators to create and manage quizzes, while participants can attempt published quizzes, view their results, track performance, and check leaderboards.

## Features

### Authentication

- User registration
- User authentication
- Role-based access for Admin and Participant
- User profile

### Admin Features

- Create, view, update, and delete quizzes
- Manage quiz questions
- Manage question options
- Publish and unpublish quizzes
- View quiz leaderboards

### Participant Features

- View published quizzes
- Start quiz attempts
- Submit answers
- Automatic answer evaluation
- View quiz results
- View quiz history
- Track performance statistics

### Additional Features

- Automatic marks and percentage calculation
- Correct, wrong, and unanswered answer tracking
- Prevention of duplicate answers for the same question
- Pagination for list APIs
- API documentation using Swagger UI

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- drf-spectacular
- Swagger / OpenAPI

## Project Structure

```text
Task-5_Online_Quiz_System/
│
├── manage.py
├── requirements.txt
├── README.md
│
├── quiz_system/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── users/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
└── quizs/
    ├── migrations/
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    ├── permissions.py
    ├── paginations.py
    └── admin.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/samikshadongre916/CODSOFT.git
```

### 2. Navigate to the project directory

```bash
cd CODSOFT/Task-5_Online_Quiz_System
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```bash
.\venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

The application will be available at:

`http://127.0.0.1:8000/`

## API Documentation

Swagger UI:

`http://127.0.0.1:8000/api/docs/`

OpenAPI Schema:

`http://127.0.0.1:8000/api/schema/`

## API Testing

APIs can be tested using Swagger UI.

The following functionalities can be tested:

- User registration and authentication
- Quiz creation and management
- Question and option management
- Starting and submitting quizzes
- Automatic result calculation
- Quiz history and performance
- Quiz leaderboard
