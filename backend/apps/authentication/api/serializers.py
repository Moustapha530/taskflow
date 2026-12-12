from typing import Any

from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractBaseUser


User = get_user_model()



class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    
    class Meta:
        model = User
        fields = ['password', 'name', 'lastname', 'email']
        read_only_fields = ['id']
        
    def create(self, validated_data: dict[str, Any]) -> AbstractBaseUser:        
        return User.objects.create_user(username=validated_data['email'], **validated_data)
        