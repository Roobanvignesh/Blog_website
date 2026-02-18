import os
import django
import urllib.request
from django.core.files.base import ContentFile
from django.utils.text import slugify

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Blog

def fix_images():
    print("--- Fixing Remaining 2 Images ---")
    
    # Targeted fixes for the remaining 2 posts
    fix_map = {
        "Characters That Stay With Me": "1440404653325-ab127d49abc1", # Film reel
        "Cricket Excites Me": "1540747913346-19e32dc3e97e", # Stadium (Verified)
    }

    headers = {'User-Agent': 'Mozilla/5.0'}

    for keyword, photo_id in fix_map.items():
        try:
            blog = Blog.objects.filter(title__contains=keyword).first()
            if not blog:
                print(f"   Warning: Post containing '{keyword}' not found.")
                continue
                
            print(f"Updating: {blog.title}")
            
            image_url = f"https://images.unsplash.com/photo-{photo_id}?auto=format&fit=crop&w=1200&q=80"
            
            req = urllib.request.Request(image_url, headers=headers)
            with urllib.request.urlopen(req, timeout=15) as response:
                content = response.read()
                filename = f"{slugify(blog.title)}_featured.jpg"
                blog.featured_image.save(filename, ContentFile(content), save=True)
                print(f"   Success: Applied image {photo_id}")
                
        except Exception as e:
            print(f"   Error for '{keyword}': {str(e)}")

    print("--- Fix Complete ---")

if __name__ == '__main__':
    fix_images()
