import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Category

print("Current Categories:")
for cat in Category.objects.all():
    print(f"- {cat.category_name}")
