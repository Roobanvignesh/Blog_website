import os
import django
import urllib.request
import time
from django.core.files.base import ContentFile

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Blog, Category

def populate_images():
    print("🚀 Starting Image Population...")

    # Map categories to search terms for better relevance
    category_keywords = {
        "Mindset & Discipline": "discipline,motivation,workout",
        "Hustle & Career": "office,business,money",
        "Tech & Coding": "code,computer,programming,technology",
        "Fitness & Aesthetics": "gym,fitness,muscle",
        "Modern Dating": "couple,love,dating",
        "Finance & Investing": "money,finance,stock-market,chart"
    }

    posts = Blog.objects.all()
    
    if not posts.exists():
        print("⚠️ No posts found. Run populate_mindset.py first.")
        return

    for post in posts:
        # Check if post already has an image
        if post.featured_image:
            print(f"⏩ Skipping (already has image): {post.title}")
            continue

        cat_name = post.category.category_name
        keywords = category_keywords.get(cat_name, "blog,writing")
        
        print(f"🖼️  Fetching image for '{post.title}' ({cat_name})...")
        
        # Unsplash Source
        image_url = f"https://source.unsplash.com/800x600/?{keywords}"
        
        try:
            # Create a request with a user agent to avoid bot blocking
            req = urllib.request.Request(
                image_url, 
                data=None, 
                headers={
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
                }
            )
            
            with urllib.request.urlopen(req, timeout=10) as response:
                if response.status == 200:
                    content = response.read()
                    filename = f"post_{post.id}.jpg"
                    
                    # Save to the ImageField
                    post.featured_image.save(filename, ContentFile(content), save=True)
                    print(f"✅ Assigned image to: {post.title}")
                else:
                    print(f"❌ Failed to download image (Status {response.status})")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        # Sleep to be nice to the API
        time.sleep(1)

    print("✅ Image Population Complete.")

if __name__ == '__main__':
    populate_images()
