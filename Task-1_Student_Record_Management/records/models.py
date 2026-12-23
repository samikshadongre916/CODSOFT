from django.db import models


    #student model
# ? length restriction apply here
class Student(models.Model):
    first_name = models.CharField(max_length = 50)
    last_name = models.CharField(max_length = 50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15,unique=True)
    enrollment_number = models.CharField(unique=True)
    year = models.PositiveSmallIntegerField()
    department = models.CharField(max_length=100)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} - {self.last_name}"

#course model
# ? length restriction apply here
class Course(models.Model):
    course_code = models.CharField(max_length=20, unique=True)
    course_name = models.CharField(max_length=200, unique=True)
    department = models.CharField(max_length=100)
    duration = models.PositiveSmallIntegerField()
    description = models.TextField(blank=True)
    max_students = models.PositiveSmallIntegerField()
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.course_name

    
#enrollment model
class Enrollment(models.Model):
    student = models.ForeignKey(
        Student, 
        on_delete=models.CASCADE,
        related_name='enrollments'
    )
    course = models.ForeignKey(
        Course, 
        on_delete=models.CASCADE,
        related_name='enrollments'
    )
    enrollment_date = models.DateTimeField(auto_now_add=True)

    # to prevent same user to enroll for same course
    # it check on database lever
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student','course'],
                name='unique_student_course_enrollment'
            )
        ]

        def __str__(self):
            return f"{self.student} - {self.course}"

