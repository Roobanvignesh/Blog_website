import os
import django
import random
import urllib.request
import time
from django.utils.text import slugify
from django.core.files.base import ContentFile

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Category, Blog, Comment
from django.contrib.auth.models import User

def update_content():
    print("--- Starting Database Cleanup ---")
    # 1. Cleanup existing data
    deleted_blogs, _ = Blog.objects.all().delete()
    print(f"Deleted {deleted_blogs} Blog Posts")
    deleted_cats, _ = Category.objects.all().delete()
    print(f"Deleted {deleted_cats} Categories")
    deleted_comments, _ = Comment.objects.all().delete()
    print(f"Deleted {deleted_comments} Comments")

    # 2. Ensure we have an author
    user = User.objects.first()
    if not user:
        print("No users found! Creating a default superuser 'admin'.")
        user = User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    else:
        print(f"Using existing author: {user.username}")

    # 3. Define New Content
    # ... (content remains same)
    # 3. Define New Content
    # Format: Category Name: [ (Title, Short Desc, Body), ... ]
    content_map = {
        "Cinema": {
            "keywords": "movies,cinema,theater,film",
            "posts": [
                (
                    "Post 1 — Why Movies Are My Escape",
                    "Movies are my favorite way to relax and disconnect from daily stress.",
                    "Movies are my favorite way to relax and disconnect from daily stress. A good film can transport me into a different world, making me laugh, think, or feel deeply. Whether it’s action, drama, or emotional stories, cinema helps me recharge."
                ),
                (
                    "Post 2 — Characters That Stay With Me",
                    "Some movie characters feel real because of their struggles, courage, or transformation.",
                    "Some movie characters feel real because of their struggles, courage, or transformation. These characters inspire me and sometimes even influence how I see life and people around me."
                )
            ]
        },
        "Sports": {
            "keywords": "cricket,stadium,athlete,sports",
            "posts": [
                (
                    "Post 1 — Why Cricket Excites Me",
                    "Cricket is not just a sport — it’s emotion, strategy, and thrill combined.",
                    "Cricket is not just a sport — it’s emotion, strategy, and thrill combined. The tension of a close match, the joy of a big shot, and the unpredictability of the game make it incredibly exciting to watch."
                ),
                (
                    "Post 2 — What Sports Teach Me About Life",
                    "Sports teach discipline, patience, teamwork, and resilience.",
                    "Sports teach discipline, patience, teamwork, and resilience. Winning feels great, but losing teaches stronger lessons about improvement and determination."
                )
            ]
        },
        "Personal Character": {
            "keywords": "persistence,responsibility,growth,motivation",
            "posts": [
                (
                    "Post 1 — My Strength: Responsibility and Persistence",
                    "I consider myself a responsible person who takes commitments seriously.",
                    "I consider myself a responsible person who takes commitments seriously. Even when things are difficult, I try to stay persistent and keep moving forward."
                ),
                (
                    "Post 2 — Growing Into a Better Version of Myself",
                    "I believe personal growth never stops.",
                    "I believe personal growth never stops. Every experience — success or failure — shapes who I am becoming. My goal is to grow not just professionally, but as a person."
                )
            ]
        },
        "Interests & Curiosity": {
            "keywords": "curiosity,learning,knowledge,books",
            "posts": [
                (
                    "Post 1 — My Curiosity Drives My Learning",
                    "I enjoy exploring new topics, especially technology and self-improvement.",
                    "I enjoy exploring new topics, especially technology and self-improvement. Curiosity pushes me to ask questions, try new things, and expand her understanding of the world."
                ),
                (
                    "Post 2 — Things I Want to Learn in Life",
                    "There are many skills and ideas I want to explore.",
                    "There are many skills and ideas I want to explore — from advanced technology to creative abilities. Learning keeps life interesting and full of possibilities."
                )
            ]
        },
        "Hobbies": {
            "keywords": "drawing,writing,cooking,hobbies",
            "posts": [
                (
                    "Post 1 — Drawing and Writing as Self-Expression",
                    "Drawing and writing allow me to express thoughts and creativity in a peaceful way.",
                    "Drawing and writing allow me to express thoughts and creativity in a peaceful way. These hobbies help me relax, focus, and communicate ideas beyond words."
                ),
                (
                    "Post 2 — Cooking Brings Creativity to Everyday Life",
                    "Cooking is both useful and enjoyable.",
                    "Cooking is both enjoyable and useful. Trying new recipes and preparing food gives me satisfaction, especially when others enjoy what I make."
                )
            ]
        },
        "Career": {
            "keywords": "career,developer,office,future,coding",
            "posts": [
                (
                    "Post 1 — Starting My Career as a Fresher",
                    "As a recent graduate, I am building my career step by step.",
                    "As a recent graduate, I am building my career step by step. Learning technologies, working on projects, and improving my skills are all part of this journey."
                ),
                (
                    "Post 2 — My Vision for the Future",
                    "I want a career where I can continuously learn, contribute meaningful work, and grow.",
                    "I want a career where I can continuously learn, contribute meaningful work, and grow as both a professional and a person. Success for me means progress, not just position."
                )
            ]
        }
    }

    print("--- Injecting New Categories and Posts ---")

    for cat_name, data in content_map.items():
        # Create Category
        category, created = Category.objects.get_or_create(category_name=cat_name)
        if created:
            print(f"Created Category: {cat_name}")
        
        keywords = data["keywords"]
        for title, short_desc, body in data["posts"]:
            # Create Blog
            blog = Blog.objects.create(
                title=title,
                slug=slugify(title),
                category=category,
                author=user,
                short_description=short_desc,
                blog_body=body,
                status="Published",
                is_featured=random.choice([True, False]),
            )
            print(f"Created Post: {title}")

            # Fetch Image
            print(f"Fetching image for '{title}'...")
            # Using LoremFlickr which is more reliable for category-based images
            image_url = f"https://loremflickr.com/800/600/{keywords.replace(' ', ',')}"
            try:
                req = urllib.request.Request(
                    image_url, 
                    headers={'User-Agent': 'Mozilla/5.0'}
                )
                with urllib.request.urlopen(req, timeout=15) as response:
                    if response.status == 200:
                        blog.featured_image.save(f"post_{blog.id}.jpg", ContentFile(response.read()), save=True)
                        print(f"   Image saved with keywords: {keywords}")
                    else:
                        print(f"   Image download failed (Status {response.status})")
            except Exception as e:
                print(f"   Image error: {e}")
            
            time.sleep(0.5)

    print("Success: All content updated!")

if __name__ == '__main__':
    update_content()
