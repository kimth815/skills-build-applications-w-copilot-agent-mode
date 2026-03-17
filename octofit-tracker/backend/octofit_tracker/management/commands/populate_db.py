from django.core.management.base import BaseCommand

from octofit_tracker.models import Activity, Leaderboard, Team, User, Workout


class Command(BaseCommand):
    help = 'octofit_db 데이터베이스에 테스트 데이터를 입력합니다.'

    def handle(self, *args, **options):
        # Clear dependent collections first, then parent collections.
        Activity.objects.all().delete()
        Workout.objects.all().delete()
        Leaderboard.objects.all().delete()
        User.objects.all().delete()
        Team.objects.all().delete()

        marvel_team = Team.objects.create(name='marvel team', universe='Marvel')
        dc_team = Team.objects.create(name='dc team', universe='DC')

        heroes = [
            {
                'full_name': 'Tony Stark',
                'hero_name': 'Iron Man',
                'email': 'ironman@octofit.com',
                'team': marvel_team,
                'power_level': 95,
            },
            {
                'full_name': 'Peter Parker',
                'hero_name': 'Spider-Man',
                'email': 'spiderman@octofit.com',
                'team': marvel_team,
                'power_level': 88,
            },
            {
                'full_name': 'Bruce Wayne',
                'hero_name': 'Batman',
                'email': 'batman@octofit.com',
                'team': dc_team,
                'power_level': 92,
            },
            {
                'full_name': 'Clark Kent',
                'hero_name': 'Superman',
                'email': 'superman@octofit.com',
                'team': dc_team,
                'power_level': 99,
            },
        ]

        user_records = [User.objects.create(**hero) for hero in heroes]

        for idx, user in enumerate(user_records, start=1):
            Activity.objects.create(
                user=user,
                activity_type='HIIT',
                duration_minutes=30 + idx * 5,
                calories_burned=350 + idx * 40,
            )
            Workout.objects.create(
                user=user,
                title=f'{user.hero_name} Strength Circuit',
                intensity='High' if user.power_level >= 90 else 'Medium',
                duration_minutes=40,
                recommendation=f'{user.hero_name} 맞춤 전신 트레이닝 루틴',
            )

        rankings = sorted(user_records, key=lambda item: item.power_level, reverse=True)
        for rank, user in enumerate(rankings, start=1):
            Leaderboard.objects.create(user=user, score=user.power_level * 10, rank=rank)

        self.stdout.write(self.style.SUCCESS('octofit_db 테스트 데이터 적재 완료'))
