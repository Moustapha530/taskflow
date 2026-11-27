from uuid import uuid4
from django.db import models
from django.contrib.auth.models import AbstractBaseUser

class User(AbstractBaseUser):
    id = models.UUIDField(primary_key=True, default=uuid4, blank=True, editable=False)
    email = models.EmailField(unique=True, max_length=120)
    profile_img = models.ImageField(upload_to='user_profiles/')
    
    class Meta:
        ordering = ['name', 'last_name', 'email']
        
    def __str__(self) -> str:
        return self.get_username()
    
    def save(self, *args, **kwargs) -> None:
        if not id:
            id = uuid4()
            
        super().save(*args, **kwargs)