from uuid import uuid4
from django.db import models
from django.conf import settings

class TaskList(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False, blank=True)
    title = models.CharField(max_length=200)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='tasklists')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(blank=True)
    
    class Meta:
        ordering = ['title', '-created_at', '-updated_at']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(created_at__lt=models.F('updated_at')),
                name='updated_at_must_be_grater_than_created_at'
            )
        ]
        
    def save(self, *args, **kwargs) -> None:
        if not self.id:
            self.id = uuid4()
    
        super().save(*args, **kwargs)
        
    def __str__(self) -> str:
        return f'{self.title} : {self.id}'
        
class Task(models.Model):
    class Status(models.TextChoices):
        DONE = 'done', 'Done'
        PROCESSING = 'processing', 'In progress'
        PENDING = 'pending', 'Pending'
        ARCHIVED = 'archived', 'Archived'
    
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False, blank=True)
    title = models.CharField(max_length=150)
    description = models.TextField(max_length=3000)
    status = models.CharField(max_length=30, choices=Status.choices)
    tasklist = models.ForeignKey(TaskList, on_delete=models.CASCADE, related_name='tasks')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at', 'title']
    
    def save(self, *args, **kwargs) -> None:
        if not self.id:
            self.id = uuid4()
            
        super().save(*args, **kwargs)
    
    def __str__(self) -> str:
        return f'{self.title} : {self.id}'