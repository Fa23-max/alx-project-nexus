from django.contrib.auth.models import User
from rest_framework import generics, permissions
from rest_framework.serializers import ModelSerializer
from drf_spectacular.utils import extend_schema, OpenApiExample

class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password']
        )
        return user

@extend_schema(
    summary="Register a new user",
    description="Create a new user account. No authentication required.",
    tags=['Authentication'],
    examples=[
        OpenApiExample(
            'User Registration',
            value={
                "username": "newuser",
                "email": "user@example.com",
                "password": "securepassword123"
            }
        )
    ]
)
class RegisterView(generics.CreateAPIView):
    """
    Register a new user account.
    
    Creates a new user with username, email, and password.
    No authentication required.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]
