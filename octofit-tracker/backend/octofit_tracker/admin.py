from django.contrib import admin

from .models import Activity, Leaderboard, Team, User, Workout


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'universe')
    search_fields = ('name', 'universe')


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'hero_name', 'full_name', 'email', 'team', 'power_level')
    list_filter = ('team',)
    search_fields = ('hero_name', 'full_name', 'email')


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'activity_type', 'duration_minutes', 'calories_burned', 'performed_at')
    list_filter = ('activity_type',)
    search_fields = ('user__hero_name',)


@admin.register(Leaderboard)
class LeaderboardAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'score', 'rank', 'updated_at')
    ordering = ('rank',)


@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'title', 'intensity', 'duration_minutes', 'created_at')
    list_filter = ('intensity',)
    search_fields = ('title', 'user__hero_name')
