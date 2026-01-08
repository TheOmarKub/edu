from rest_framework import routers
from rest_framework_nested import routers as nested_routers
from django.urls import path, include
from .views import CourseViewSet, EnrollmentViewSet

router = routers.DefaultRouter()
router.register(r'courses', CourseViewSet, basename='courses')

courses_router = nested_routers.NestedDefaultRouter(router, r'courses', lookup='course')
courses_router.register(r'enrollments', EnrollmentViewSet, basename='course-enrollments')

urlpatterns = [
    path('', include(router.urls)),
    path('', include(courses_router.urls)),
]
