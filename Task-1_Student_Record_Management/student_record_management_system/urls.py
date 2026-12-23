from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from records import views

urlpatterns = [
    # student urls
    path('admin/', admin.site.urls),
    path('students/',views.get_students,name='get_students'),
    path('students/<int:student_id>/',views.get_student,name='get_student'), 
    path('students/create/',views.create_student,name='create_student'),
    path('students/<int:student_id>/change/',views.update_student,name='update_student'),
    path('students/<int:student_id>/partial/change/',views.partially_update_student,name='partially_update_student'),
    path('students/<int:student_id>/delete/',views.delete_student,name='delete_student'), 


    # course urls    
    path('courses/',views.get_courses,name='get_courses'),
    path('courses/<int:course_id>/',views.get_course,name='get_course'), 
    path('courses/create/',views.create_course,name='create_course'),
    path('courses/<int:course_id>/change/',views.update_course,name='update_course'),
    path('courses/<int:course_id>/partial/change/',views.partially_update_course,name='partially_update_course'),
    path('courses/<int:course_id>/delete/',views.delete_course,name='delete_course'),


    # Enrollment
    path('enrollments/',views.get_enrollments,name='get_enrollments'),
    path('enrollments/create/',views.create_enrollment,name='create_enrollment'),
    path('enrollments/<int:enrollment_id>/change/',views.change_enrollment,name='change_enrollment'),
    path('enrollments/<int:enrollment_id>/delete/',views.delete_enrollment,name='delete_enrollment'),


    # for swagger view
    # Generate OpenAPI schema
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # Display interactive Swagger documentation
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]