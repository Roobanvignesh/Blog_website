
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from django.contrib.auth.models import User

users = User.objects.all()
if not users:
    print("No users found.")
else:
    for user in users:
        print(f"Username: {user.username}, Is Superuser: {user.is_superuser}, Email: {user.email}")
