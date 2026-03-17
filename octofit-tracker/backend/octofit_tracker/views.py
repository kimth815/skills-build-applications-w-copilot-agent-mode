from rest_framework import viewsets

from .models import Activity, Leaderboard, Team, User, Workout
from .serializers import (
    ActivitySerializer,
    LeaderboardSerializer,
    TeamSerializer,
    UserSerializer,
    WorkoutSerializer,
)


class TeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.all().order_by('id')
    serializer_class = TeamSerializer
    http_method_names = ['get', 'post', 'put', 'patch', 'delete', 'head', 'options']


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.select_related('team').all().order_by('id')
    serializer_class = UserSerializer
    http_method_names = ['get', 'post', 'put', 'patch', 'delete', 'head', 'options']


class ActivityViewSet(viewsets.ModelViewSet):
    queryset = Activity.objects.select_related('user').all().order_by('id')
    serializer_class = ActivitySerializer
    http_method_names = ['get', 'post', 'put', 'patch', 'delete', 'head', 'options']


class LeaderboardViewSet(viewsets.ModelViewSet):
    queryset = Leaderboard.objects.select_related('user').all().order_by('rank', 'id')
    serializer_class = LeaderboardSerializer
    http_method_names = ['get', 'post', 'put', 'patch', 'delete', 'head', 'options']


class WorkoutViewSet(viewsets.ModelViewSet):
    queryset = Workout.objects.select_related('user').all().order_by('id')
    serializer_class = WorkoutSerializer
    http_method_names = ['get', 'post', 'put', 'patch', 'delete', 'head', 'options']
