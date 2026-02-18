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
    print("🚀 Starting '23 Year Old Boy Mindset' Content Injection...")

    # 1. Ensure we have a user (author)
    user = User.objects.first()
    if not user:
        print("⚠️ No users found! Creating a default superuser 'admin' with password 'admin'.")
        user = User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    else:
        print(f"👤 Using existing author: {user.username}")

    # 2. Define Mindset Categories
    categories = [
        "Mindset & Discipline",
        "Hustle & Career",
        "Tech & Coding",
        "Fitness & Aesthetics",
        "Modern Dating",
        "Finance & Investing"
    ]

    cat_objects = {}
    for cat_name in categories:
        cat, created = Category.objects.get_or_create(category_name=cat_name)
        cat_objects[cat_name] = cat
        if created:
            print(f"✅ Created Category: {cat_name}")
        else:
            print(f"ℹ️ Category exists: {cat_name}")

    # 3. Define Mindset Blog Posts
    # (Title, Category, Short Description, Body)
    posts = [
        (
            "Why Your 20s Are for Building, Not Partying",
            "Mindset & Discipline",
            "If you want to be exceptional, you have to do what 99% of people aren't doing. Your 20s are the foundation.",
            """Your 20s are not for 'finding yourself' by getting wasted every weekend. They are for **building yourself**.
            
            Every hour you spend scrolling TikTok or hungover is an hour you just stole from your future self. 
            
            **The Protocol:**
            1. Wake up at 5:00 AM.
            2. Hit the gym before the world wakes up.
            3. Deep work for 4 hours.
            4. Learn a high-income skill (like Coding or Sales).
            
            Stop drifting. Start conquering."""
        ),
        (
            "The Tech Stack You Need to Master in 2026",
            "Tech & Coding",
            "Don't waste time on dying languages. Here is the ultimate tech stack to secure a $150k job this year.",
            """Technology moves fast. If you're still learning jQuery, you're already behind.
            
            **The Modern Stack:**
            *   **Frontend**: React (or Next.js) + Tailwind CSS.
            *   **Backend**: Python (Django/FastAPI) or Go.
            *   **AI**: Learn how to integrate LLMs (OpenAI API, LangChain).
            
            It's not just about coding anymore; it's about **building products**. Become a full-stack engineer who understands business value."""
        ),
        (
            "Gym Routine for the Busy Developer",
            "Fitness & Aesthetics",
            "Sitting at a desk all day is killing your gains. Here is the optimal 4-day split to get jacked while coding.",
            """Coding posture is the enemy of aesthetics. You need to counteract the slouch.
            
            **The Split (Upper/Lower):**
            *   **Monday**: Upper Power (Bench, Rows, OHP).
            *   **Tuesday**: Lower Power (Squat, Deadlift).
            *   **Thursday**: Upper Hypertrophy.
            *   **Friday**: Lower Hypertrophy.
            
            **Focus:** Face pulls and deadlifts. Fix that posture. Look like a Greek God, code like a wizard."""
        ),
        (
            "Financial Freedom: First $100k is the Hardest",
            "Finance & Investing",
            "The math behind compounding interest and why you need to invest early. Stop buying liabilities.",
            """Charlie Munger said it best: 'The first $100k is a bâ€”ch, but you gotta do it.'
            
            Once you hit $100k invested:
            1. Compound interest starts doing the heavy lifting.
            2. Opportunities come to you.
            3. You sleep better at night.
            
            **Action Plan:**
            *   Live below your means.
            *   Invest 20% of income into S&P 500.
            *   Build a side hustle (SaaS, Agency).
            """
        ),
        (
            "Monk Mode: How to Disappear and Do Deep Work",
            "Mindset & Discipline",
            "Distraction is the killer of dreams. Learn how to enter Monk Mode to finish your projects.",
            """You say you want success, but you check Instagram every 10 minutes.
            
            **Monk Mode Rules:**
            1. No social media.
            2. No alcohol/weed.
            3. Minimal socializing.
            4. Pure focus on ONE goal.
            
            Try it for 30 days. You will recognize yourself in the mirror."""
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
            # Using a default placeholder logic or rely on existing 'featured_image' field handling.
            # Ideally user should upload, but we'll try to set a path if one exists or leave default?
            # Model says: featured_image = models.ImageField(upload_to='uploads/%Y/%m/%d')
            # We will use a dummy assignment or we might fail if file doesn't exist.
            # Let's try to just leave it blank if allowed, or assign a default one that we know exists.
            # Assuming 'uploads/default.jpg' exists or we can skip image validation for script.
        )
        print(f"📝 Created Post: {title}")

    print("✅ Content Injection Complete. Go refresh your homepage!")

if __name__ == '__main__':
    populate()
