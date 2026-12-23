from rest_framework.decorators import api_view
from .models import Student, Course, Enrollment
from .serializers import StudentSerializer,CourseSerializer, EnrollmentSerializer, EnrollmentUpdateSerializer
from django.db.models import Q
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiResponse
from django.shortcuts import get_object_or_404
from django.http import Http404
from rest_framework.pagination import PageNumberPagination

def get_record(model, record_id, message):
    try:
        return model.objects.get(id=record_id)
    except (model.DoesNotExist, ValueError, TypeError):
        raise Http404(message)

# student

# get all students
@extend_schema(
    parameters=[
        # swagger bars for filter and search view
        OpenApiParameter(
            name='search',
            type=str,
            location=OpenApiParameter.QUERY,
            description='Search students by name, email, enrollment number'
            ),
        OpenApiParameter(
            name='department',
            type=str,
            location=OpenApiParameter.QUERY,
            description='Filter students by department'
            ),
        OpenApiParameter(
            name='year',
            type=int,
            location=OpenApiParameter.QUERY,
            description='Filter students by academic year'
            ),
        OpenApiParameter(
            name='ordering',
            type=str,
            location=OpenApiParameter.QUERY,
            description='Sort students by first_name, last_name, year or department. Add - for descending order.'
            )
    ],
    responses={200: StudentSerializer(many=True)}
)

@api_view(['GET'])
def get_students(request):
    students = Student.objects.all().order_by('id')
    search = request.query_params.get('search')
    department = request.query_params.get('department')
    year = request.query_params.get('year')
    ordering = request.query_params.get('ordering')
    if search:
        students = students.filter(
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(email__icontains=search) |
            Q(enrollment_number__icontains=search)
        )
    if department:
        students = students.filter(department__iexact=department)
    if year:
        students = students.filter(year=year)    
    if ordering:
        students = students.order_by(ordering)

    paginator = PageNumberPagination()
    paginator.page_size = 10
    paginated_students = paginator.paginate_queryset(students, request)
    serializer = StudentSerializer(paginated_students, many=True)
    return paginator.get_paginated_response(serializer.data)

# get student by id 
@extend_schema(
    responses={
        200: StudentSerializer,
        404: OpenApiResponse(description='Student not found !')
    }
)
@api_view(['GET'])
def get_student(request, student_id):
    student = get_record(Student, student_id, "Student not found!")


    serializer = StudentSerializer(student)
    return Response(
        serializer.data,
        status = status.HTTP_200_OK 
    )

# add student details
@extend_schema(
        request=StudentSerializer,
        responses={201: StudentSerializer,
                   400: OpenApiResponse(description="Invalid data")}
)
@api_view(['POST'])
def create_student(request):
    serializer = StudentSerializer(data=request.data)
    if serializer.is_valid():
        # ,save() : when data sends to serializer "Model.Serializer" knows which Model = Student to use this saves data to dabase into that model 
        # so no need to right this orm
        # Student.objects.create(**serializer.validated_data)
        serializer.save()
        
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

# update student all details
@extend_schema(
        request=StudentSerializer,
        responses={200: StudentSerializer,
                   400: OpenApiResponse(description="Invalid data"),
                   404: OpenApiResponse(description="Student Not Found !")}
)
@api_view(['PUT'])
def update_student(request, student_id):
    student = get_record(Student, student_id, "Student not found!")
    # The serializer now knows which record to update and what new data to validate.
    serializer = StudentSerializer(student,data=request.data)

    if serializer.is_valid():
        # it seperates the fields and values of validated data
        for fields, values in serializer.validated_data.items():
            # It assigns a new value to an attribute of the existing student object
            setattr(student, fields, values)
        student.save()

        return Response(
            StudentSerializer(student).data,
            status=status.HTTP_200_OK
        )
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# partially update student details
@extend_schema(
        request=StudentSerializer,
        responses={200: StudentSerializer,
                   400: OpenApiResponse(description="Invalid data"),
                   404: OpenApiResponse(description="Student Not Found !")}
)
@api_view(['PATCH'])
def partially_update_student(request, student_id):
    student = get_record(Student, student_id, "Student not found!")

    # The serializer now knows which record to update and what new data to validate.
    serializer = StudentSerializer(student,data=request.data, partial=True)

    if serializer.is_valid():
        # it seperates the fields and values of validated data
        for fields, values in serializer.validated_data.items():
            # It assigns a new value to an attribute of the existing student object
            setattr(student, fields, values)
        student.save()

        return Response(
            StudentSerializer(student).data,
            status=status.HTTP_200_OK
        )
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# delete student details
@extend_schema(
        responses={
            200: OpenApiResponse(description="Deleted Successfully !"),
            404: OpenApiResponse(description="Student Not Found !")
        }
        )
@api_view(['DELETE'])
def delete_student(request, student_id):
    student = get_record(Student, student_id, "Student not found!")
    student.delete()

    return Response(
        {"Message":"Student deleted successfully"},
        status=status.HTTP_200_OK
    )


# course

# get all courses
@extend_schema(
    parameters=[
        # swagger bars for filter and search view
        OpenApiParameter(
            name='search',
            type=str,
            location=OpenApiParameter.QUERY,
            description='Search courses by course name, course code'
            ),
        OpenApiParameter(
            name='department',
            type=str,
            location=OpenApiParameter.QUERY,
            description='Filter course by department'
            ),
        OpenApiParameter(
            name='duration',
            type=int,
            location=OpenApiParameter.QUERY,
            description='Filter course by duration'
            ),
        OpenApiParameter(
            name='ordering',
            type=str,
            location=OpenApiParameter.QUERY,
            description='Sort courses by course_name, department, duration. Add - for descending order.'
            )
    ],
    responses={200: CourseSerializer(many=True)}
)
@api_view(['GET'])
def get_courses(request):
    courses = Course.objects.all().order_by('id')
    search = request.query_params.get('search')
    department = request.query_params.get('department')
    duration = request.query_params.get('duration')
    ordering = request.query_params.get('ordering')
    if search:
        courses = courses.filter(
            Q(course_code__icontains=search) |
            Q(course_name__icontains=search)
        )

    if department:
        courses = courses.filter(department__iexact=department)
    if duration:
        # it's a number
        courses = courses.filter(duration=duration)
    if ordering:
        courses = courses.order_by(ordering)

    paginator = PageNumberPagination()
    paginator.page_size = 10
    paginated_courses = paginator.paginate_queryset(courses, request)
    serializer = CourseSerializer(paginated_courses, many=True)
    return paginator.get_paginated_response(serializer.data)

# get course by id 
@extend_schema(
    responses={
        200: CourseSerializer,
        404: OpenApiResponse(description='Course not found')
    }
)
@api_view(['GET'])
def get_course(request, course_id):
    course = get_record(Course, course_id, "Course not found!")
    serializer = CourseSerializer(course)
    return Response(
        serializer.data,
        status = status.HTTP_200_OK 
    )

# add course details
@extend_schema(
        request=CourseSerializer,
        responses={201: CourseSerializer,
                   400: OpenApiResponse(description="Invalid data")
        }
)
@api_view(['POST'])
def create_course(request):
    serializer = CourseSerializer(data=request.data)
    if serializer.is_valid():
        # ,save() : when data sends to serializer "Model.Serializer" knows which Model = Student to use this saves data to dabase into that model 
        # so no need to right this orm
        # Student.objects.create(**serializer.validated_data)
        serializer.save()
        
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

# update course all details
@extend_schema(
        request=CourseSerializer,
        responses={200: CourseSerializer,
                   400: OpenApiResponse(description="Invalid data"),
                   404: OpenApiResponse(description='Course not found')}
)
@api_view(['PUT'])
def update_course(request, course_id):
    course = get_record(Course, course_id, "Course not found!")

    # The serializer now knows which record to update and what new data to validate.
    serializer = CourseSerializer(course,data=request.data)

    if serializer.is_valid():
        # it seperates the fields and values of validated data
        for fields, values in serializer.validated_data.items():
            # It assigns a new value to an attribute of the existing student object
            setattr(course, fields, values)
        course.save()

        return Response(
            CourseSerializer(course).data,
            status=status.HTTP_200_OK
        )
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# partially update course details
@extend_schema(
        request=CourseSerializer,
        responses={200: CourseSerializer,
                   400: OpenApiResponse(description="Invalid data"),
                   404: OpenApiResponse(description='Course not found')}
)
@api_view(['PATCH'])
def partially_update_course(request, course_id):
    course = get_record(Course, course_id, "Course not found!")

    # The serializer now knows which record to update and what new data to validate.
    serializer = CourseSerializer(course,data=request.data, partial=True)

    if serializer.is_valid():
        # it seperates the fields and values of validated data
        for fields, values in serializer.validated_data.items():
            # It assigns a new value to an attribute of the existing student object
            setattr(course, fields, values)
        course.save()

        return Response(
            CourseSerializer(course).data,
            status=status.HTTP_200_OK
        )
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# delete course details
@extend_schema(
        responses={200: OpenApiResponse(description="Deleted Successfully !"),
                   404: OpenApiResponse(description='Course not found')}
)
@api_view(['DELETE'])
def delete_course(request, course_id):
    course = get_record(Course, course_id, "Course not found!")

    course.delete()

    return Response(
        {"Message":"Course deleted successfully"},
        status=status.HTTP_200_OK
    )

# enrollment
@extend_schema(
    parameters=[
        # swagger bars for filter and search view
        OpenApiParameter(
            name='search',
            type=str,
            location=OpenApiParameter.QUERY,
            description='Search enrollment by course name, student name'
            ),
        OpenApiParameter(
            name='year',
            type=int,
            location=OpenApiParameter.QUERY,
            description='Filter enrollments by year'
            ),
        OpenApiParameter(
            name='department',
            type=str,
            location=OpenApiParameter.QUERY,
            description='Filter enrollments by department'
            ),
        OpenApiParameter(
            name='duration',
            type=int,
            location=OpenApiParameter.QUERY,
            description='Filter enrollments by duration'
            )
    ],
    responses={200: EnrollmentSerializer(many=True)}
)
@api_view(['GET'])
def get_enrollments(request):
    enrollments =Enrollment.objects.all().order_by('id')
    search = request.query_params.get('search')
    department = request.query_params.get('department')
    year = request.query_params.get('year')
    duration = request.query_params.get('duration')
    # search by field referense variable because Enrollment has foriegnkey(they are references)
    # now dont use objects with enrollment variable  already done here "Enrollment.objects.all()""
    if search:
        enrollments = enrollments.filter(
            Q(student__first_name__icontains=search) |
            Q(student__last_name__icontains=search) |
            Q(course__course_name__icontains=search)
        )
    if year:
        enrollments = enrollments.filter(student__year=year)
    if department:
        enrollments = enrollments.filter(student__department__iexact=department)
    if duration:
        enrollments = enrollments.filter(course__duration=duration)

    paginator = PageNumberPagination()
    paginator.page_size = 10
    paginated_enrollments = paginator.paginate_queryset(enrollments, request)
    serializer = EnrollmentSerializer(paginated_enrollments, many=True)
    return paginator.get_paginated_response(serializer.data)



# get enrollment by id
@extend_schema(
        responses={200:EnrollmentSerializer,
                   404:OpenApiResponse(description="Enrollment Not Found !")}
)
@api_view(['GET'])
def get_enrollment(request, enrollment_id):
    enrollment = get_record(Enrollment, enrollment_id, "Enrollment not found!")
    serializer = EnrollmentSerializer(enrollment)
    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )



# create enrollment
@extend_schema(
        request=EnrollmentSerializer,
        responses={201:EnrollmentSerializer,
                   400: OpenApiResponse(
            description="Invalid data, duplicate enrollment or course full")}
)
@api_view(['POST'])
def create_enrollment(request):
    serializer = EnrollmentSerializer(data=request.data)
    if serializer.is_valid():
        # it will return object not just ids because enrollment serializer has foeign keys not id fields
        # DRF understands:
        # student: 5 means Student whose primary key is 5.
        # course: 2 means Course whose primary key is 2.
        # By default, DRF's ModelSerializer represents ForeignKey relationships using primary keys.
        student = serializer.validated_data['student']
        course = serializer.validated_data['course']
        
        duplicate_enrolled = Enrollment.objects.filter(student=student, course=course).exists()
        if not duplicate_enrolled:
            enrolled = Enrollment.objects.filter(course=course).count()
            available = course.max_students - enrolled
            if available > 0:
                # pass student object fetch from database not id's (enrollment model requirement)
                enrollment = Enrollment.objects.create(student=student, course=course)
                return Response(
                    EnrollmentSerializer(enrollment).data, 
                    status=status.HTTP_201_CREATED
                )
            return Response(
                {"error":"The course is full !"},
                status=status.HTTP_400_BAD_REQUEST
                )
        return Response(
            {"error":"This student has already enrolle to this course !"},
            status=status.HTTP_400_BAD_REQUEST
        )
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
        )


# update enrollment
@extend_schema(
    request=EnrollmentUpdateSerializer,
    responses={
        200:EnrollmentSerializer,
        400:OpenApiResponse(description="Invalid Data or Course is Full !"),
        404:OpenApiResponse(description="Enrollment not Found !")}
)
@api_view(['PATCH'])
def change_enrollment(request, enrollment_id):
    enrollment = get_record(Enrollment, enrollment_id, "Enrollment not found!")
    course_id = request.data.get('course_id')
    if course_id:
        try:
            course = Course.objects.get(id=course_id)
        except Course.DoesNotExist:
            return Response(
                {"error":"Course not found !"},
                status=status.HTTP_404_NOT_FOUND
            )
        if course != enrollment.course:
            duplicate = Enrollment.objects.filter(
                student=enrollment.student,
                course=course
            ).exists()

            if duplicate:
                return Response(
                    {"error": "This student is already enrolled in this course!"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            enrolled = Enrollment.objects.filter(course=course).count()
            available = course.max_students - enrolled
            if available > 0:
                enrollment.course = course
                enrollment.save()
                serializer = EnrollmentSerializer(enrollment)
                return Response(
                        serializer.data,
                        status=status.HTTP_200_OK
                    )
            return Response(
                {"error":"The course is full !"},
                status=status.HTTP_400_BAD_REQUEST
                )
        return Response(
                {"error":"Alredy enrolled for same course !"},
                status=status.HTTP_400_BAD_REQUEST
            )

    return Response(
            {"error":"Invalid Data"},
            status=status.HTTP_400_BAD_REQUEST
            )

# delete enrollment
@extend_schema(
    responses={200:OpenApiResponse(description="Deleted Successfully !"),
               404:OpenApiResponse(description="Enrollment not Found !")}
)    
@api_view(['DELETE'])
def delete_enrollment(request, enrollment_id):
    enrollment = get_record(Enrollment, enrollment_id, "Enrollment not found!")
    enrollment.delete()
    return Response(
        {"Message":"Enrollment deleted successfully"},
        status=status.HTTP_200_OK
    )