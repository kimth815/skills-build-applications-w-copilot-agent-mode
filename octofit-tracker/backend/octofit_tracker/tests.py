from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Activity, Leaderboard, Team, User, Workout


class OctofitCollectionsApiTests(APITestCase):
    def setUp(self):
        self.team = Team.objects.create(name='marvel team', universe='Marvel')
        self.user = User.objects.create(
            full_name='Tony Stark',
            hero_name='Iron Man',
            email='ironman-tests@octofit.com',
            team=self.team,
            power_level=95,
        )
        Activity.objects.create(
            user=self.user,
            activity_type='HIIT',
            duration_minutes=35,
            calories_burned=390,
        )
        Leaderboard.objects.create(user=self.user, score=950, rank=1)
        Workout.objects.create(
            user=self.user,
            title='Iron Man Strength Circuit',
            intensity='High',
            duration_minutes=40,
            recommendation='고강도 전신 근력 루틴',
        )

    def test_api_root_returns_all_collection_links(self):
        response = self.client.get(reverse('api-root'))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('users', response.data)
        self.assertIn('teams', response.data)
        self.assertIn('activities', response.data)
        self.assertIn('leaderboard', response.data)
        self.assertIn('workouts', response.data)

    def test_users_collection_endpoint(self):
        response = self.client.get('/api/users/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_teams_collection_endpoint(self):
        response = self.client.get('/api/teams/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_activities_collection_endpoint(self):
        response = self.client.get('/api/activities/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_leaderboard_collection_endpoint(self):
        response = self.client.get('/api/leaderboard/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)

    def test_workouts_collection_endpoint(self):
        response = self.client.get('/api/workouts/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)
