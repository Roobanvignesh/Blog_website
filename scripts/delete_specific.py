import os
import django
from django.db.models import Q

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Category, Blog

def delete_specific():
    print("🔍 Searching for categories to delete...")
    
    # Keywords to search for
    keywords = ['Politics', 'Technology', 'Business', 'Tech', 'Finance']
    
    # query for categories containing these keywords (case insensitive)
    query = Q()
    for word in keywords:
        query |= Q(category_name__icontains=word)
    
    cats_to_delete = Category.objects.filter(query)
    
    if not cats_to_delete.exists():
        print("ℹ️ No matching categories found to delete.")
        return

    print(f"⚠️ Found {cats_to_delete.count()} categories to delete:")
    for cat in cats_to_delete:
        print(f"  - {cat.category_name}")
        
    # Execute deletion
    count, _ = cats_to_delete.delete()
    print(f"✅ Successfully deleted {count} categories and their posts.")

if __name__ == '__main__':
    delete_specific()
