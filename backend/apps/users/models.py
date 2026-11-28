from uuid import uuid4
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    
    id = models.UUIDField(primary_key=True, default=uuid4, blank=True, editable=False)
    name = models.CharField(max_length=120)
    lastname = models.CharField(max_length=120)
    email = models.EmailField(unique=True, max_length=120)
    profile_img = models.ImageField(upload_to='user_profiles/')
    
    REQUIRED_FIELDS = ['name', 'lastname', 'email']
    
    class Meta:
        ordering = ['name', 'lastname', 'email']
        
    def __str__(self) -> str:
        return self.get_fullname()
    
    def save(self, *args, **kwargs) -> None:
        if not id:
            id = uuid4()
            
        super().save(*args, **kwargs)