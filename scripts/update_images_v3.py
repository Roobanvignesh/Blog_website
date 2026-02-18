import os
import django
import urllib.request
from django.core.files.base import ContentFile
from django.utils.text import slugify

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Blog

def update_post_images():
    print("--- Updating Blog Post Images with Premium Visuals ---")
    
    # Map title substrings to verified premium Unsplash IDs
    image_map = {
        "Movies Are My Escape": "1489599849927-2ee91cede3ba", # Cinema theater
        "Characters That Stay With Me": "1485095329441-dbf51cc3c44c", # Film projector
        "Cricket Excites Me": "1531415080293-233a5959265e", # Cricket action
        "Sports Teach Me": "1540747913346-19e32dc3e97e", # Stadium/Sports
        "Responsibility and Persistence": "1464822759023-fed622ff2c3b", # Mountain peak
        "Better Version of Myself": "1524178232363-1fb2b075b655", # Sprout/Growth
        "Curiosity Drives My Learning": "1507413245164-6160d8298b31", # Curiosity/Lab
        "Learn in Life": "1456513080510-7bf3a84b82f8", # Books/Learning
        "Drawing and Writing": "1513364776144-60967b0f800f", # Art/Drawing
        "Cooking Brings Creativity": "1556910103-1c02745aae4d", # Chef/Cooking
        "Career as a Fresher": "1498050108023-c5249f4df085", # Laptop/Coding
        "Vision for the Future": "1451187580459-43490279c0fa", # Tech/Future
    }

    headers = {'User-Agent': 'Mozilla/5.0'}

    for keyword, photo_id in image_map.items():
        try:
            # Match post by substring to avoid encoding issues
            blog = Blog.objects.filter(title__contains=keyword).first()
            if not blog:
                print(f"   Warning: Post containing '{keyword}' not found.")
                continue
                
            print(f"Updating: {blog.title}")
            
            # Use specific Unsplash Photo URL format
            image_url = f"https://images.unsplash.com/photo-{photo_id}?auto=format&fit=crop&w=1200&q=80"
            
            req = urllib.request.Request(image_url, headers=headers)
            with urllib.request.urlopen(req, timeout=15) as response:
                content = response.read()
                filename = f"{slugify(blog.title)}_featured.jpg"
                blog.featured_image.save(filename, ContentFile(content), save=True)
                print(f"   Success: Applied image {photo_id}")
                
        except Exception as e:
            print(f"   Error for '{keyword}': {str(e)}")

    print("--- Image Update Complete ---")

if __name__ == '__main__':
    update_post_images()
