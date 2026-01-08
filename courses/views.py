from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Course, Enrollment
from .serializers import CourseSerializer, EnrollmentSerializer, CourseSummarySerializer
from .permissions import IsOwnerOrStaff, IsEnrollmentOwnerOrReadOnly
from drf_yasg.utils import swagger_auto_schema

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().select_related('owner').annotate(enrollments_count=Count('enrollments'))
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrStaff]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['level', 'created_at']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at']
    ordering = ['created_at']

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @method_decorator(cache_page(60))  # cache 60 seconds
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @swagger_auto_schema(responses={200: CourseSummarySerializer(many=True)})
    @action(detail=False, url_path='popular')
    def popular(self, request):
        top_courses = self.queryset.annotate(num_enrollments=Count('enrollments')).order_by('-num_enrollments')[:5]
        serializer = self.get_serializer(top_courses, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(responses={200: CourseSummarySerializer()})
    @action(detail=True, url_path='summary')
    def summary(self, request, pk=None):
        course = self.get_object()
        serializer = CourseSummarySerializer(course)
        return Response(serializer.data)


class EnrollmentViewSet(viewsets.ModelViewSet):
    serializer_class = EnrollmentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsEnrollmentOwnerOrReadOnly]

    def get_queryset(self):
        return Enrollment.objects.filter(course_id=self.kwargs['course_pk']).select_related('student', 'course')

    def perform_create(self, serializer):
        serializer.save(student=self.request.user, course_id=self.kwargs['course_pk'])
