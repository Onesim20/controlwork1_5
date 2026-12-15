
from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """Читать можно всем, менять и удалять объект может только его автор."""

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.author == request.user