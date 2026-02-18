import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from assignments.models import About
from blogs.models import Category, Blog

print("--- Final Verification ---")

# Check Categories
print(f"Categories Count: {Category.objects.count()}")
print(f"Categories: {[c.category_name for c in Category.objects.all()]}")

# Check Posts
print(f"Posts Count: {Blog.objects.count()}")

# Check About Content
about = About.objects.first()
if about:
    print(f"About Heading: {about.about_heading}")
    print(f"About Description Length: {len(about.about_description)}")
    print(f"About Description snippet: {about.about_description[:100]}...")
else:
    print("About entry not found!")

print("\n--- Verification Complete ---")
