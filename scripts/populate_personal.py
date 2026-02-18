import os
import django
import random
from django.utils.text import slugify

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Category, Blog
from django.contrib.auth.models import User

def populate():
    print("🚀 Starting 'Personal Blog' Content Injection...")

    # 1. Ensure we have a user (author)
    user = User.objects.first()
    if not user:
        print("⚠️ No users found! Creating a default superuser 'admin' with password 'admin'.")
        user = User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    else:
        print(f"👤 Using existing author: {user.username}")

    # 2. Define Personal Blog Categories
    categories = [
        "Cinema",
        "Sports",
        "Lifestyle"
    ]

    cat_objects = {}
    for cat_name in categories:
        cat, created = Category.objects.get_or_create(category_name=cat_name)
        cat_objects[cat_name] = cat
        if created:
            print(f"✅ Created Category: {cat_name}")
        else:
            print(f"ℹ️ Category exists: {cat_name}")

    # 3. Define Sample Blog Posts
    posts = [
        (
            "The 10 Best Movies of 2025 So Far",
            "Cinema",
            "A curated list of the must-watch films that have defined this year, from indie gems to blockbuster hits.",
            """2025 has been an incredible year for cinema. 
            
            **Top Picks:**
            1. *The Midnight Echo* - A gripping sci-fi thriller.
            2. *Canvas of Dreams* - Visually stunning animation.
            3. *Silent Roads* - A drama that will leave you in tears.
            
            Grab your popcorn!"""
        ),
        (
            "Why Football is More Than Just a Game",
            "Sports",
            "Exploring the cultural impact of football and why it unites us all.",
            """Football isn't just 22 players chasing a ball. It's valid tribalism, it's hope, it's despair.
            
            **Key Moments:**
            *   The last minute winners.
            *   The underdog stories.
            *   The global community.
            
            Get out there and play."""
        ),
        (
            "Weekend Getaway: Seeking Solitude",
            "Lifestyle",
            "Sometimes you just need to disconnect. Here is my experience with a digital detox.",
            """I turned off my phone for 48 hours. Here is what happened:
            
            1. **Better Sleep**: No blue light before bed.
            2. **Mental Clarity**: My anxiety dropped significantly.
            3. **Creativity**: I started writing again.
            
            Highly recommend finding your quiet place."""
        )
    ]

    # Create Posts
    for title, cat_name, short_desc, body in posts:
        category = cat_objects[cat_name]
        
        # Check if post exists to avoid duplicates
        if Blog.objects.filter(title=title).exists():
            print(f"⏩ Post exists: {title}")
            continue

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
        print(f"📝 Created Post: {title}")

    print("✅ personal Blog Content Injection Complete!")

if __name__ == '__main__':
    populate()
