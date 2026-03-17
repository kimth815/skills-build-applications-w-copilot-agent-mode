from bson import ObjectId
from rest_framework import serializers

from .models import Activity, Leaderboard, Team, User, Workout


class ObjectIdToStringModelSerializer(serializers.ModelSerializer):
    """Convert ObjectId values to strings for API responses."""

    def to_representation(self, instance):
        data = super().to_representation(instance)
        for key, value in data.items():
            if isinstance(value, ObjectId):
                data[key] = str(value)
        return data


class TeamSerializer(ObjectIdToStringModelSerializer):
    class Meta:
        model = Team
        fields = ['id', 'name', 'universe']


class UserSerializer(ObjectIdToStringModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'full_name', 'hero_name', 'email', 'power_level', 'team']


class ActivitySerializer(ObjectIdToStringModelSerializer):
    class Meta:
        model = Activity
        fields = [
            'id',
            'activity_type',
            'duration_minutes',
            'calories_burned',
            'performed_at',
            'user',
        ]


class LeaderboardSerializer(ObjectIdToStringModelSerializer):
    class Meta:
        model = Leaderboard
        fields = ['id', 'score', 'rank', 'updated_at', 'user']


class WorkoutSerializer(ObjectIdToStringModelSerializer):
    class Meta:
        model = Workout
        fields = [
            'id',
            'title',
            'intensity',
            'duration_minutes',
            'recommendation',
            'created_at',
            'user',
        ]
