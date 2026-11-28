from django.contrib.auth.models import AbstractBaseUser
from rest_framework.request import Request
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import Token

ACCESS_COOKIE = 'access_token'

class CookieJWTAuthentication(JWTAuthentication):
    """Read the access token from a cookie."""

    def authenticate(self, request: Request) -> tuple[AbstractBaseUser, Token] | None:
        raw_token: str | None = request.COOKIES.get(ACCESS_COOKIE)
        if raw_token is None:
            return None
        
        validate_token = self.get_validated_token(raw_token)
        return self.get_user(validate_token), validate_token
    