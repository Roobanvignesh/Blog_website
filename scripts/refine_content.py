import os
import django
from django.utils.text import slugify

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from blogs.models import Category, Blog
from django.contrib.auth.models import User

def refine():
    print("🚀 Starting Content Refinement...")

    user = User.objects.first()
    if not user:
        user = User.objects.create_superuser('admin', 'admin@example.com', 'admin')

    # 1. DELETE Unwanted Categories
    unwanted = [
        "Tech & Coding",
        "Fitness & Aesthetics",
        "Modern Dating",
        "Finance & Investing",
        "Lifestyle", # Converting to "Career Growth"
        "Draft"      # Just in case
    ]
    
    for cat_name in unwanted:
        try:
            cat = Category.objects.get(category_name=cat_name)
            count = cat.blog_set.count()
            cat.delete()
            print(f"🗑️ Deleted Category: {cat_name} ({count} posts removed)")
        except Category.DoesNotExist:
            print(f"⚠️ Category not found (already deleted?): {cat_name}")

    # 2. DEFINE New Structure
    # Category -> List of Posts (Title, Description, Body)
    content_map = {
        "Cinema": [
            (
                "Ponniyin Selvan: Mani Ratnam's Magnum Opus",
                "A visual spectacle that brought the Chola dynasty to life. A deep dive into the characters and the grandeur.",
                """Based on Kalki's iconic novel, Ponniyin Selvan is not just a movie; it's an emotion for Tamils.
                
                **Highlights:**
                *   **Vandiyathevan's Journey:** Karthi stole the show.
                *   **Music:** AR Rahman's score transported us to the 10th century.
                *   **Grandeur:** The visuals were grounded yet majestic.
                """
            ),
            (
                "Why 'Kaithi' Worked Without a Heroine",
                "Lokesh Kanagaraj proved that a strong script and direction are all you need.",
                """Kaithi broke stereotypes in Indian cinema. No songs, no romance, just a night full of action and emotion.
                
                It set the benchmark for the LCU (Lokesh Cinematic Universe)."""
            )
        ],
        "Sports": [
            (
                "Virat Kohli: The Definition of Discipline",
                "How Kohli transformed Indian cricket culture through sheer fitness and intent.",
                """It's not just about the cover drives. It's about the diet, the gym sessions, and the refusal to accept mediocrity.
                
                Virat Kohli changed the way Indian cricketers looked at fitness. He made running between the wickets as celebrated as hitting sixes."""
            ),
            (
                "2011 World Cup: The Night India Stopped",
                "Reliving the magic of Dhoni's six and the tears of a billion people.",
                """'Dhoni finishes off in style!'
                
                Those words are etched in history. It wasn't just a trophy; it was a tribute to Sachin Tendulkar and a statement to the world."""
            )
        ],
        "Career Growth": [
            (
                "Career Growth vs Comfort Zone",
                "You cannot have both. Growth happens when you step into the unknown.",
                """If you are the smartest person in the room, you are in the wrong room.
                
                **Tips for Growth:**
                1.  Take on projects that scare you.
                2.  Network with people ahead of you.
                3.  Never stop upskilling."""
            )
        ],
        "Mindset & Discipline": [
            (
                "The Monk Mode Protocol",
                "Distraction is the enemy. Learn to disconnect to reconnect with your goals.",
                """Identify your non-negotiables. Sleep, Deep Work, and Physical Activity. 
                Everything else is secondary."""
            )
        ],
        "Reading Books": [
            (
                "Harry Potter: More Than Just Magic",
                "Why JK Rowling's world resonates with adults just as much as kids.",
                """It’s a story about friendship, courage, and the choice between what is right and what is easy.
                
                Who didn't wait for their Hogwarts letter?"""
            ),
            (
                "Ponniyin Selvan: The Novel Experience",
                "Reading the original Tamil saga vs watching the movie.",
                """The detail in Kalki's writing is unmatched. The political intrigue, the descriptions of the Chola empire, and the wit of Vandiyathevan make the 5-volume journey worth every second."""
            )
        ]
    }

    # 3. POPULATE Content
    for cat_name, posts in content_map.items():
        category, _ = Category.objects.get_or_create(category_name=cat_name)
        print(f"📂 Processing Category: {cat_name}")
        
        for title, short_desc, body in posts:
            if not Blog.objects.filter(title=title).exists():
                Blog.objects.create(
                    title=title,
                    slug=slugify(title),
                    category=category,
                    author=user,
                    short_description=short_desc,
                    blog_body=body,
                    status="Published",
                    is_featured=False
                )
                print(f"   📝 Created Post: {title}")
            else:
                print(f"   ⏩ Post exists: {title}")

    print("✅ Content Refinement Complete.")

if __name__ == '__main__':
    refine()
