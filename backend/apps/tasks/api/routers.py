from rest_framework.routers import DefaultRouter
from .views import TaskViewSet, TaskListViewSet

router = DefaultRouter()
router.register('tasks/', TaskViewSet)
router.register('tasklists/', TaskListViewSet)