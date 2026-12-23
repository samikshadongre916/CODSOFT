from rest_framework import serializers
from .models import Student, Course, Enrollment


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
        read_only_fields = [
            'id',
            'created_date',
            'updated_date'
            ]

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'
        read_only_fields = [
            'id',
            'created_date',
            'updated_date'
        ]


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'
        read_only_fields = [
            'id',
            'enrollment_date'
        ]
        validators = []

    # prevent duplicate enrollment
    def validate(self, data):
        student = data.get('student')
        course = data.get('course')

        # For PATCH, use existing values if not provided
        if self.instance:
            student = data.get('student', self.instance.student)
            course = data.get('course', self.instance.course)

        if Enrollment.objects.filter(
            student=student,
            course=course
        ).exclude(id=self.instance.id if self.instance else None).exists():

            raise serializers.ValidationError(
                "This student is already enrolled in this course!"
            )

        return data

class EnrollmentUpdateSerializer(serializers.Serializer):
    course_id = serializers.IntegerField()