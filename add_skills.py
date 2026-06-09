import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'freelance_platform.settings')
django.setup()

# Import the Skill model
from profiles.models import Skill

# List of skills to add
skills = [
    # Web Development
    'HTML', 'CSS', 'JavaScript', 'TypeScript', 'React', 'Angular', 'Vue.js',
    'Node.js', 'Express.js', 'Django', 'Flask', 'Ruby on Rails', 'PHP',
    'Laravel', 'WordPress', 'Shopify', 'Wix', 'Webflow',
    
    # Mobile Development
    'iOS Development', 'Android Development', 'React Native', 'Flutter',
    'Swift', 'Kotlin', 'Xamarin',
    
    # Design
    'UI Design', 'UX Design', 'Graphic Design', 'Logo Design', 'Illustration',
    'Animation', 'Photoshop', 'Illustrator', 'Figma', 'Sketch', 'InDesign',
    
    # Marketing
    'SEO', 'SEM', 'Social Media Marketing', 'Content Marketing', 'Email Marketing',
    'Google Ads', 'Facebook Ads', 'Instagram Marketing', 'TikTok Marketing',
    
    # Writing
    'Copywriting', 'Content Writing', 'Technical Writing', 'Editing',
    'Proofreading', 'Translation', 'Transcription',
    
    # Data & Analytics
    'Data Analysis', 'Data Science', 'Machine Learning', 'Deep Learning',
    'SQL', 'Python', 'R', 'Tableau', 'Power BI', 'Excel',
    
    # Video & Audio
    'Video Editing', 'Video Production', 'Animation', 'Voice Over',
    'Audio Editing', 'Podcast Production', 'Music Production',
    
    # Business
    'Business Strategy', 'Project Management', 'Virtual Assistant',
    'Customer Service', 'Accounting', 'Financial Analysis', 'Legal Consulting',
    
    # Other
    '3D Modeling', 'Game Development', 'Blockchain', 'NFT', 'AR/VR Development'
]

# Add skills to the database
for skill_name in skills:
    skill, created = Skill.objects.get_or_create(name=skill_name)
    if created:
        print(f"Added skill: {skill_name}")
    else:
        print(f"Skill already exists: {skill_name}")

print("Skills added successfully!")
