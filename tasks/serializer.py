from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.email")

    class Meta:
        model = Task
        fields = (
            "id", "title", "description", "status",
            "project", "owner", "created_at", "updated_at"
        )
