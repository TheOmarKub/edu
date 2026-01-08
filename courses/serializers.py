from rest_framework import serializers
from .models import Course, Enrollment

class EnrollmentSerializer(serializers.ModelSerializer):
    student = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Enrollment
        fields = ['id', 'course', 'student', 'status', 'created_at']
        read_only_fields = ['student', 'created_at']

class CourseSerializer(serializers.ModelSerializer):
    owner = serializers.StringRelatedField(read_only=True)
    enrollments_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'level', 'owner', 'created_at', 'enrollments_count']
        read_only_fields = ['owner', 'created_at', 'enrollments_count']

class CourseSummarySerializer(serializers.ModelSerializer):
    enrollments_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Course
        fields = ['id', 'title', 'level', 'enrollments_count']
