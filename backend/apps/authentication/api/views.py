from django.conf import settings
from django.contrib.auth import get_user_model

from rest_framework import status
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.generics import CreateAPIView
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .serializers import RegisterSerializer
from ..authentication import ACCESS_COOKIE

User = get_user_model()
REFRESH_COOKIE = 'refresh_token'
REFRESH_PATH = '/api/auth/'

def set_auth_cookies(reponse: Response, access: str, refresh: str | None = None) -> None:
    secure = settings.DEBUG
    reponse.set_cookie(
        ACCESS_COOKIE, access, max_age=5*60, httponly=True,
        secure=secure, samesite='Lax', path='/',
    )
    
    if refresh is not None:
        reponse.set_cookie(
            REFRESH_COOKIE, refresh, max_age=7*24*3600, httponly=True,
            secure=secure, samesite='Lax', path=REFRESH_PATH,
        )
        
class RegisterView(CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

class LoginView(TokenObtainPairView):    
    def post(self, request: Request, *args, **kwargs) -> Response:
        response= super().post(request, *args, **kwargs)
        if response.status_code == status.HTTP_200_OK:
            set_auth_cookies(response, response.data['access'], response.data['refresh'])
            response.data = {'detail': 'Logged in'}
            
        return response
    
    
class RefreshView(TokenRefreshView):
    def post(self, request: Request, *args, **kwargs) -> Response:
        refresh = request.COOKIES.get(REFRESH_COOKIE)
        if refresh is None:
            return Response({'detail': 'No refresh token'}, status=status.HTTP_401_UNAUTHORIZED)
        
        serializer = self.get_serializer_class(data={'refresh': refresh})
        serializer.is_valid(raise_exception=True)
        
        response = Response({'detail': 'Token refreshed'})
        set_auth_cookies(response, serializer.validated_data['access'], serializer.validated_data.get('refresh'))
        return response


class LogoutView(APIView):
    permission_classes = [AllowAny]
    
    def post(self, request: Request) -> Response:
        refresh = request.COOKIES.get(REFRESH_COOKIE)
        if refresh is not None:
            try:
                RefreshToken(refresh).blacklist
            except TokenError:
                pass
        response = Response(status=status.HTTP_204_NO_CONTENT)
        response.delete_cookie(ACCESS_COOKIE)
        response.delete_cookie(REFRESH_COOKIE, path=REFRESH_PATH)
        return response 