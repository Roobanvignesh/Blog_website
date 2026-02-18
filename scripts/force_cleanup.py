import os
import django
from django.db.models import Q

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Category

def force_cleanup():
    print("🔍 Analysis of Categories...")
    
    # The whitelist of categories we WANT to keep
    keeper_categories = [
        "Mindset & Discipline",
        "Hustle & Career",
        "Tech & Coding",
        "Fitness & Aesthetics",
        "Modern Dating",
        "Finance & Investing"
    ]
    
    all_cats = Category.objects.all()
    print(f"Total Categories Found: {all_cats.count()}")
    
    deleted_count = 0
    for cat in all_cats:
        if cat.category_name not in keeper_categories:
            print(f"❌ Deleting unwanted category: '{cat.category_name}'")
            cat.delete()
            deleted_count += 1
        else:
            print(f"✅ Keeping: '{cat.category_name}'")
            
    print(f"\nSummary: Deleted {deleted_count} categories.")
    print("Remaining Categories:")
    for cat in Category.objects.all():
        print(f"- {cat.category_name}")

if __name__ == '__main__':
    force_cleanup()
