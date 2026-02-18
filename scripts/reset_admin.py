
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from django.contrib.auth.models import User

try:
    if User.objects.filter(username='admin').exists():
        user = User.objects.get(username='admin')
        user.set_password('admin')
        user.save()
        print("✅ Password for user 'admin' has been reset to 'admin'.")
    else:
        User.objects.create_superuser('admin', 'admin@example.com', 'admin')
        print("✅ Superuser 'admin' created with password 'admin'.")
except Exception as e:
    print(f"❌ Error: {e}")
