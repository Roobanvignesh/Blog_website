import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Category, Blog, Comment

def clean_database():
    print("🧹 Starting Database Cleanup...")

    # 1. Delete all Blogs
    deleted_blogs, _ = Blog.objects.all().delete()
    print(f"🗑️  Deleted {deleted_blogs} Blog Posts")

    # 2. Delete all Categories
    deleted_cats, _ = Category.objects.all().delete()
    print(f"🗑️  Deleted {deleted_cats} Categories")
    
    # 3. Delete all Comments (Cascaded usually, but good to be sure)
    deleted_comments, _ = Comment.objects.all().delete()
    print(f"🗑️  Deleted {deleted_comments} Comments")

    print("✨ Database is now fresh and clean!")

if __name__ == '__main__':
    clean_database()
