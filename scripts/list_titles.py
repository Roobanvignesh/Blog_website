import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Blog

for b in Blog.objects.all():
    print(f"TITLE:{b.title}")
