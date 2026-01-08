from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from .models import Task
from .serializer import TaskSerializer
from common.permissions import check_owner_or_admin
from common.pagination import DefaultPagination

class TaskViewSet(ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = DefaultPagination

    def get_queryset(self):
        user = self.request.user
        if user.role == "admin":
            return Task.objects.all()
        return Task.objects.filter(owner=user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def perform_update(self, serializer):
        check_owner_or_admin(self.request, self.get_object())
        serializer.save()

    def perform_destroy(self, instance):
        check_owner_or_admin(self.request, instance)
        instance.delete()
