from rest_framework.generics import RetrieveUpdateDestroyAPIView

from .serializer import UserSerializer
from .permissions import IsOwnerOrReadOnly

class UserDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsOwnerOrReadOnly]
    
    