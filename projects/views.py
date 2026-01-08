from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Project
from .serializers import ProjectSerializer
from common.permissions import check_owner_or_admin


class ProjectViewSet(ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "admin":
            return Project.objects.all()
        return Project.objects.filter(owner=user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def perform_update(self, serializer):
        check_owner_or_admin(self.request, self.get_object())
        serializer.save()

    def perform_destroy(self, instance):
        check_owner_or_admin(self.request, instance)
        instance.delete()
