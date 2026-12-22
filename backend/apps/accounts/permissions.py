from rest_framework.permissions import SAFE_METHODS, BasePermission

from .models import User


class IsOwnerOrManagerReadOnly(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        if request.method in SAFE_METHODS:   # just viewing
            return request.user.role in (User.Role.OWNER, User.Role.MANAGER)
        return request.user.role == User.Role.OWNER   # changing