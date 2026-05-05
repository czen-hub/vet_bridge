from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User
from .serializers import RegisterSerializer, UserSerializer

# AllowAny = no login required to access this endpoint
# anyone can register without being logged in first
@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    # pass the data coming from React into the serializer to validate it
    serializer = RegisterSerializer(data=request.data)
    
    if serializer.is_valid():
        # data is clean - create the user in the database
        user = serializer.save()
        
        # generate JWT tokens for the new user so they are logged in immediately after registering
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'user': UserSerializer(user).data,  # send back safe user info
            'refresh': str(refresh),             # refresh token - lasts 7 days
            'access': str(refresh.access_token), # access token - lasts 60 minutes
        }, status=status.HTTP_201_CREATED)       # 201 means something was successfully created
    
    # data was invalid - send back the errors so React can show them to the user
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  # 400 means bad request


# AllowAny = no login required
# anyone can try to log in
@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    try:
        # check if the user exists in the database
        user = User.objects.get(username=username)
        
        # check_password compares the plain text password against the hashed one in the database
        if user.check_password(password):
            refresh = RefreshToken.for_user(user)
            return Response({
                'user': UserSerializer(user).data,
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            })
        else:
            return Response(
                {'error': 'Invalid password'},
                status=status.HTTP_400_BAD_REQUEST
            )
    except User.DoesNotExist:
        return Response(
            {'error': 'User not found'},
            status=status.HTTP_404_NOT_FOUND  # 404 means not found
        )


# IsAuthenticated = must be logged in to access this endpoint
# returns the profile of whoever is currently logged in
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):
    # request.user is automatically set by Django from the JWT token
    serializer = UserSerializer(request.user)
    return Response(serializer.data)