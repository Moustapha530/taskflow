from django.db.models import QuerySet
from rest_framework import status
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.viewsets import ViewSet

from .serializers import TaskSerializer, TaskListSerializer
from .permissions import IsOwner
from ..models import Task, TaskList

class TaskListViewSet(ViewSet):
    serializer_class = TaskListSerializer
    queryset = TaskList.objects.all()
    permission_classes = [IsOwner]
    
    def get_queryset(self) -> QuerySet[TaskList]:
        return TaskList.objects.filter(created_by=self.request.user)
    
class TaskViewSet(ViewSet):
    serializer_class = TaskSerializer
    queryset = Task.objects.all()
    permission_classes = [IsOwner]
    
    def get_queryset(self) -> QuerySet[Task]:
        return Task.objects.filter(tasklist__created_by=self.request.user)