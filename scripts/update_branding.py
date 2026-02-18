import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_main.settings')
django.setup()

from assignments.models import About

def update_branding():
    print("--- Updating Branding and About Content ---")
    
    about_text = """RV Diaries is a personal blog where I share my thoughts, interests, and experiences beyond just career and academics. It reflects my passion for cinema, sports, creativity, and continuous learning. Through this space, I express my personality, curiosity, and hobbies such as drawing, writing, and cooking.

This blog also captures my journey toward building a meaningful career while growing as a person. RV Diaries is not only about achievements but about everyday moments, reflections, and the experiences that shape who I am."""

    # Update or create the About record
    about_obj = About.objects.first()
    if not about_obj:
        About.objects.create(
            about_heading="About Me",
            about_description=about_text
        )
        print("Created new About entry.")
    else:
        about_obj.about_heading = "About Me"
        about_obj.about_description = about_text
        about_obj.save()
        print("Updated existing About entry.")

    print("--- Branding and About Content Update Complete ---")

if __name__ == '__main__':
    update_branding()
