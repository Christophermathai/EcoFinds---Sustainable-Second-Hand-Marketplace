import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from marketplace.models import Category, Listing

class Command(BaseCommand):
    help = 'Seeds the database with categories and demo data.'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database...')

        # Create categories
        categories = ['Electronics', 'Books', 'Clothing', 'Home & Garden', 'Toys']
        for category_name in categories:
            Category.objects.get_or_create(name=category_name)

        # Create users and listings
        if User.objects.count() > 1: # Assuming admin user exists
            users = User.objects.exclude(username='admin')
            if not users.exists():
                self.stdout.write(self.style.WARNING('No non-admin users found. Creating some.'))
                for i in range(5):
                    User.objects.create_user(f'user{i}', f'user{i}@example.com', 'password123')
                users = User.objects.exclude(username='admin')
        else:
            self.stdout.write(self.style.WARNING('No non-admin users found. Creating some.'))
            for i in range(5):
                User.objects.create_user(f'user{i}', f'user{i}@example.com', 'password123')
            users = User.objects.exclude(username='admin')


        conditions = ['NEW', 'LKN', 'GOOD', 'FAIR']
        for i in range(20):
            owner = random.choice(list(users))
            category = random.choice(list(Category.objects.all()))
            Listing.objects.create(
                owner=owner,
                category=category,
                title=f'Listing Title {i}',
                description=f'This is a description for listing {i}.',
                condition=random.choice(conditions),
                price=round(random.uniform(10.0, 200.0), 2),
                location=f'City {i}',
            )

        self.stdout.write(self.style.SUCCESS('Database seeded.'))
