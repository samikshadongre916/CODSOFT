# Student Record Management System

A REST API-based Student Record Management System developed using Python, Django, and Django REST Framework. The application manages student records, courses, and course enrollments through RESTful APIs.

## Technologies Used

- Python
- Django
- Django REST Framework (DRF)
- SQLite
- drf-spectacular (Swagger / OpenAPI)

## Data Models and Relationships

The application consists of three models:

- **Student:** Stores student details, including name, email, phone number, enrollment number, academic year, and department.
- **Course:** Stores course details, including course code, course name, department, duration, description, and maximum student capacity.
- **Enrollment:** Connects students with courses using ForeignKey relationships.

**Relationships:**
- One student can have multiple enrollments.
- One course can have multiple enrollments.
- Students and courses have a many-to-many relationship through the Enrollment model.

## Features

### Student Management
- Create, retrieve, update, and delete student records.
- Retrieve individual student details.
- Search and filter student records.
- Sort and paginate results.

### Course Management
- Create, retrieve, update, and delete course records.
- Retrieve individual course details.
- Search and filter courses.
- Sort and paginate results.

### Enrollment Management
- Create and retrieve student enrollments.
- Retrieve individual enrollment details.
- Change the course associated with an enrollment.
- Delete enrollments.
- Prevent duplicate enrollments.
- Check course capacity before enrollment or course changes.

### Validation and Error Handling
- Validate incoming data using Django REST Framework serializers.
- Enforce unique student and course fields.
- Prevent duplicate student-course enrollments.
- Return meaningful error responses.
- Handle requests for records that do not exist.

### API Documentation
- Interactive API documentation using Swagger UI.
- OpenAPI schema generation using drf-spectacular.

## Project Setup

### 1. Clone the Repository

```bash
git clone https://github.com/samikshadongre916/CODSOFT.git
```

### 2. Navigate to the Project Directory

```bash
cd CODSOFT/Task-1_Student_Record_Management
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

## API Documentation

Once the development server is running, access Swagger UI at:

`http://127.0.0.1:8000/api/docs/`

The API documentation allows users to explore and test the available endpoints.

## Project Structure

```text
Task-1_Student_Record_Management/
│
├── records/
├── student_record_management_system/
├── manage.py
├── requirements.txt
└── README.md
```

## Notes

- SQLite is used as the development database.
- The local database file is not included in the repository.
- Database tables are created using Django migrations.
- Student enrollment numbers are provided when creating student records.
- Duplicate enrollment of the same student in the same course is not allowed.

## Running the Project

The application runs locally using Django's development server. A separate virtual environment and local database configuration are used for this project.