from rest_framework.exceptions import PermissionDenied

def check_owner_or_admin(request, obj):
    if obj.owner != request.user and request.user.role != "admin":
        raise PermissionDenied("Not allowed")
