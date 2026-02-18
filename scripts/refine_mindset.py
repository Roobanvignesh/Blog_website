import os
import django
from django.db.models import Q

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Category

def refine_categories():
    print("💎 Refining Categories for Pure Mindset Theme...")
    
    # 1. Delete Explicitly Unwanted Categories
    unwanted = ['Politics', 'Technology', 'Business', 'Tech', 'Finance']
    # Note: 'Tech & Coding' contains 'Tech', so it might be deleted if we are not careful.
    # We want to RENAME 'Tech & Coding' and 'Finance & Investing' first if they exist, 
    # OR explicitly exclude them from deletion if we want to keep them.
    
    # Let's rename first to save them!
    try:
        cat = Category.objects.get(category_name="Tech & Coding")
        cat.category_name = "High Income Skills"
        cat.save()
        print("✅ Renamed 'Tech & Coding' -> 'High Income Skills'")
    except Category.DoesNotExist:
        pass

    try:
        cat = Category.objects.get(category_name="Finance & Investing")
        cat.category_name = "Wealth Creation"
        cat.save()
        print("✅ Renamed 'Finance & Investing' -> 'Wealth Creation'")
    except Category.DoesNotExist:
        pass

    # 2. Now delete anything that looks like Politics/Technology/Business
    # Be careful not to delete our new names
    
    # List of keywords that are absolutely banned
    banned_keywords = ['Politics', 'Technology', 'Business']
    
    for keyword in banned_keywords:
        cats = Category.objects.filter(category_name__icontains=keyword)
        for cat in cats:
            print(f"❌ Deleting Banned Category: {cat.category_name}")
            cat.delete()

    print("\n✨ Final Category List:")
    for cat in Category.objects.all():
        print(f"👉 {cat.category_name}")

if __name__ == '__main__':
    refine_categories()
