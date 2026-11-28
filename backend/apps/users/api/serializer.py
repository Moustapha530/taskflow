from rest_framework import serializers
from ..models import User

class UserSerializer(serializers.ModelSerializer):
    profile = serializers.ImageField(source='profile_img')
    
    class Meta:
        model = User
        fields = ['id', 'name', 'lastname', 'email', 'profile']
        read_only_fields = ['id']