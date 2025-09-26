from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.utils import extend_schema, OpenApiExample


@extend_schema(
    summary="Obtain JWT token pair",
    description="Authenticate with username and password to receive access and refresh tokens.",
    tags=['Authentication'],
    examples=[
        OpenApiExample(
            'Login Request',
            value={
                "username": "your_username",
                "password": "your_password"
            }
        )
    ],
    responses={
        200: OpenApiExample(
            'Successful Login',
            value={
                "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
                "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
            }
        )
    }
)
class CustomTokenObtainPairView(TokenObtainPairView):
    """
    Takes a set of user credentials and returns an access and refresh JSON web
    token pair to prove the authentication of those credentials.
    """
    pass


@extend_schema(
    summary="Refresh JWT access token",
    description="Use a refresh token to obtain a new access token.",
    tags=['Authentication'],
    examples=[
        OpenApiExample(
            'Refresh Request',
            value={
                "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
            }
        )
    ],
    responses={
        200: OpenApiExample(
            'New Access Token',
            value={
                "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
            }
        )
    }
)
class CustomTokenRefreshView(TokenRefreshView):
    """
    Takes a refresh type JSON web token and returns an access type JSON web
    token if the refresh token is valid.
    """
    pass
