from rest_framework.permissions import IsAuthenticated, SAFE_METHODS
from rest_framework.request import Request

class IsOwnerOrReadOnly(IsAuthenticated):
    def has_permission(self, request: Request, view) -> bool:
        return super().has_permission(request, view) and request.method in SAFE_METHODS
    
    def has_object_permission(self, request: Request, view, obj) -> bool:
        return super().has_object_permission(request, view, obj) and request.user.pk == obj.pk