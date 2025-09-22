from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import login, logout
from django.db.models import Q
from .models import User, UserActivity, Team
from .serializers import (
    UserSerializer, UserRegistrationSerializer, UserLoginSerializer,
    UserActivitySerializer, TeamSerializer, TeamCreateSerializer
)


class UserListCreateView(generics.ListCreateAPIView):
    """List and create users"""
    
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        queryset = User.objects.all()
        role = self.request.query_params.get('role')
        if role:
            queryset = queryset.filter(role=role)
        return queryset


class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update, or delete a user"""
    
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register_user(request):
    """Register a new user"""
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        
        # Log user activity
        UserActivity.objects.create(
            user=user,
            action='login',
            description='User registered',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT')
        )
        
        return Response({
            'user': UserSerializer(user).data,
            'token': token.key
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login_user(request):
    """Login user"""
    serializer = UserLoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        login(request, user)
        token, created = Token.objects.get_or_create(user=user)
        
        # Log user activity
        UserActivity.objects.create(
            user=user,
            action='login',
            description='User logged in',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT')
        )
        
        return Response({
            'user': UserSerializer(user).data,
            'token': token.key
        }, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def logout_user(request):
    """Logout user"""
    # Log user activity
    UserActivity.objects.create(
        user=request.user,
        action='logout',
        description='User logged out',
        ip_address=request.META.get('REMOTE_ADDR'),
        user_agent=request.META.get('HTTP_USER_AGENT')
    )
    
    logout(request)
    return Response({'message': 'Logged out successfully'}, status=status.HTTP_200_OK)


class UserActivityListView(generics.ListAPIView):
    """List user activities"""
    
    serializer_class = UserActivitySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user_id = self.request.query_params.get('user_id')
        if user_id:
            return UserActivity.objects.filter(user_id=user_id)
        return UserActivity.objects.filter(user=self.request.user)


class TeamListCreateView(generics.ListCreateAPIView):
    """List and create teams"""
    
    queryset = Team.objects.all()
    permission_classes = [permissions.IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return TeamCreateSerializer
        return TeamSerializer
    
    def get_queryset(self):
        # Users can only see teams they belong to or manage
        return Team.objects.filter(
            Q(members=self.request.user) | Q(scrum_master=self.request.user)
        ).distinct()


class TeamDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update, or delete a team"""
    
    queryset = Team.objects.all()
    serializer_class = TeamSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        # Users can only see teams they belong to or manage
        return Team.objects.filter(
            Q(members=self.request.user) | Q(scrum_master=self.request.user)
        ).distinct()


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def user_dashboard(request):
    """Get user dashboard data"""
    user = request.user
    
    # Get user's recent activities
    recent_activities = UserActivity.objects.filter(user=user)[:10]
    
    # Get user's teams
    teams = Team.objects.filter(
        Q(members=user) | Q(scrum_master=user)
    ).distinct()
    
    return Response({
        'user': UserSerializer(user).data,
        'recent_activities': UserActivitySerializer(recent_activities, many=True).data,
        'teams': TeamSerializer(teams, many=True).data
    })