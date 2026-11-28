from typing import Any

from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractBaseUser


User = get_user_model()



class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    confirmPassword = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['password', 'confirmPassword', 'name', 'lastname', 'email']
        read_only_fields = ['id']
        
    def validate(self, attrs: dict[str, Any]) -> dict[str, Any]:
        if attrs['password'] != attrs['confirmPassword']:
            raise serializers.ValidationError({
                'confirmPassword': 'The two passwword don\'t match' 
            })
            
        return super().validate(attrs)
    
    def create(self, validated_data: dict[str, Any]) -> AbstractBaseUser:
        validated_data.pop('confirmPassword')
        
        return User.objects.create(password=validated_data['password'], **validated_data)
        