import os
import django
import random
from django.utils import timezone
from datetime import timedelta
import lorem

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'freelance_platform.settings')
django.setup()

# Import models
from django.contrib.auth.models import User
from users.models import UserType
from profiles.models import Profile, Skill, Portfolio
from messaging.models import Message

# Clear existing test data
def clear_test_data():
    print("Clearing existing test data...")
    # Delete test users and their related data
    User.objects.filter(username__startswith='test_').delete()
    print("Test data cleared.")

# Create test users
def create_test_users(num_freelancers=5, num_employers=3):
    print(f"Creating {num_freelancers} freelancers and {num_employers} employers...")
    
    freelancers = []
    for i in range(1, num_freelancers + 1):
        username = f"test_freelancer_{i}"
        user = User.objects.create_user(
            username=username,
            email=f"{username}@example.com",
            password="password123",
            first_name=random.choice(["John", "Jane", "Mike", "Sarah", "David", "Emma", "Alex", "Olivia"]),
            last_name=random.choice(["Smith", "Johnson", "Williams", "Brown", "Jones", "Miller", "Davis", "Garcia"])
        )
        user_type = UserType.objects.get(user=user)
        user_type.user_type = 'freelancer'
        user_type.save()
        freelancers.append(user)
        print(f"Created freelancer: {username}")
    
    employers = []
    for i in range(1, num_employers + 1):
        username = f"test_employer_{i}"
        user = User.objects.create_user(
            username=username,
            email=f"{username}@example.com",
            password="password123",
            first_name=random.choice(["Robert", "Lisa", "Thomas", "Jennifer", "Richard", "Patricia", "Michael", "Linda"]),
            last_name=random.choice(["Wilson", "Moore", "Taylor", "Anderson", "Thomas", "Jackson", "White", "Harris"])
        )
        user_type = UserType.objects.get(user=user)
        user_type.user_type = 'employer'
        user_type.save()
        employers.append(user)
        print(f"Created employer: {username}")
    
    return freelancers, employers

# Create profiles for freelancers
def create_profiles(freelancers):
    print("Creating profiles for freelancers...")
    
    # Get all skills
    all_skills = list(Skill.objects.all())
    
    for user in freelancers:
        # Create profile
        experience_levels = ['beginner', 'intermediate', 'expert']
        profile = Profile.objects.create(
            user=user,
            title=f"Professional {random.choice(['Developer', 'Designer', 'Writer', 'Marketer', 'Consultant'])}",
            bio=lorem.paragraph(),
            experience_level=random.choice(experience_levels),
            hourly_rate=random.randint(15, 100),
            available_for_work=random.choice([True, True, False])  # More likely to be available
        )
        
        # Add random skills (3-7 skills)
        num_skills = random.randint(3, 7)
        selected_skills = random.sample(all_skills, num_skills)
        profile.skills.set(selected_skills)
        
        # Create portfolio items (1-3 items)
        num_portfolio_items = random.randint(1, 3)
        for j in range(num_portfolio_items):
            Portfolio.objects.create(
                profile=profile,
                title=f"Project {j+1}",
                description=lorem.paragraph(),
                image="profile_pics/default.jpg",  # Using default image
                url=random.choice([None, "https://example.com/project"])
            )
        
        print(f"Created profile for {user.username} with {num_skills} skills and {num_portfolio_items} portfolio items")

# Create messages between users
def create_messages(freelancers, employers):
    print("Creating messages between users...")
    
    # Create conversations between employers and freelancers
    for employer in employers:
        # Each employer messages 2-4 random freelancers
        selected_freelancers = random.sample(freelancers, random.randint(2, min(4, len(freelancers))))
        
        for freelancer in selected_freelancers:
            # Create a conversation with 2-5 messages
            num_messages = random.randint(2, 5)
            
            for i in range(num_messages):
                # Alternate sender and recipient
                if i % 2 == 0:
                    sender = employer
                    recipient = freelancer
                    content = random.choice([
                        f"Hi {freelancer.first_name}, I'm interested in your services.",
                        f"Are you available for a project starting next month?",
                        f"What's your experience with {random.choice(['Python', 'JavaScript', 'Design', 'Marketing'])}?",
                        f"Can you tell me more about your rates?",
                        f"I have a project that might be perfect for you."
                    ])
                else:
                    sender = freelancer
                    recipient = employer
                    content = random.choice([
                        f"Hello {employer.first_name}, thanks for reaching out!",
                        f"Yes, I'm available for new projects.",
                        f"I have 3+ years of experience in that field.",
                        f"My rate is flexible depending on the project scope.",
                        f"I'd be happy to discuss your project in more detail."
                    ])
                
                # Create message
                created_time = timezone.now() - timedelta(days=random.randint(0, 10), hours=random.randint(0, 23))
                is_read = random.choice([True, False]) if sender == freelancer else random.choice([True, True, False])
                
                Message.objects.create(
                    sender=sender,
                    recipient=recipient,
                    content=content,
                    is_read=is_read,
                    created_at=created_time
                )
            
            print(f"Created conversation between {employer.username} and {freelancer.username} with {num_messages} messages")

# Main function
def generate_test_data():
    clear_test_data()
    freelancers, employers = create_test_users()
    create_profiles(freelancers)
    create_messages(freelancers, employers)
    print("Test data generation complete!")
    
    print("\nTest Users:")
    print("------------")
    print("Freelancers:")
    for user in freelancers:
        print(f"  - Username: {user.username}, Password: password123")
    print("Employers:")
    for user in employers:
        print(f"  - Username: {user.username}, Password: password123")

if __name__ == "__main__":
    generate_test_data()
