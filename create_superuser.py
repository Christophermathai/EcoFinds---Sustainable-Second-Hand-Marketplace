import os
from django.contrib.auth import get_user_model
from django.core.management import call_command

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecofinds.settings')
import django
django.setup()

User = get_user_model()

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser created.')
else:
    print('Superuser already exists.')
