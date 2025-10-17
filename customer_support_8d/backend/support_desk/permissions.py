from rest_framework import permissions

class IsAdminUser(permissions.BasePermission):
    """
    Allows access only to admin users.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'admin'

class IsTeamLeader(permissions.BasePermission):
    """
    Allows access only to team leaders or admins.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and (request.user.role == 'leader' or request.user.role == 'admin')

class IsAssigneeOrReadOnly(permissions.BasePermission):
    """
    Object-level permission to only allow assignee of an object to edit it.
    Assumes the model instance has an `assignee` attribute.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.assignee == request.user