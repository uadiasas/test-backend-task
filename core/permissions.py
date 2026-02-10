from rest_framework.permissions import BasePermission
from .models import Permission


def user_has_permission(user, resource_name, action_name):
    if not user or not user.is_active:
        return False
    return Permission.objects.filter(
        role__user_roles__user=user,
        resource__name=resource_name,
        action__name=action_name,
    ).exists()


class HasResourceActionPermission(BasePermission):
    def has_permission(self, request, view):
        resource_name = getattr(view, 'required_resource', None)
        action_name = getattr(view, 'required_action', None)
        if not resource_name or not action_name:
            return False
        return user_has_permission(request.user, resource_name, action_name)


class IsAdminRole(BasePermission):
    def has_permission(self, request, view):
        return user_has_permission(request.user, 'access_control', 'manage')