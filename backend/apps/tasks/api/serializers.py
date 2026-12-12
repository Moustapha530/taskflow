from typing import Any

from rest_framework import serializers
from ..models import Task, TaskList

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
        
class TaskListSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskList
        fields = ['id', 'title', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
        
    def create(self, validated_data: dict[str, Any]) -> TaskList:
        return TaskList.objects.create(
            created_by=self.context['request'].user,
            **validated_data,
        )