from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request

from ..models import Task, TaskList

class IsOwner(IsAuthenticated):
    def has_object_permission(self, request: Request, view, obj: Task | TaskList) -> bool:
        parent = super().has_object_permission(request, view, obj)
        if isinstance(obj, TaskList):
            return parent and request.user == obj.created_by
        
        return parent and obj.tasklist.created_by == request.user