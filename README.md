# Freelance Platform

A Django-based freelancing website where freelancers can create profiles showcasing their skills and employers can find and contact them based on their requirements.

## Features

- **User Authentication**
  - Register as a freelancer or employer
  - Login/logout functionality
  - User dashboard

- **Freelancer Profiles**
  - Create and edit detailed profiles
  - Add skills from a predefined list
  - Upload portfolio items with images
  - Set hourly rates and experience level
  - Toggle availability status

- **Search and Filter**
  - Browse all freelancer profiles
  - Search by keywords
  - Filter by skills, hourly rate, and experience level

- **Messaging System**
  - Direct messaging between freelancers and employers
  - Unread message notifications
  - Conversation view with message history

## Technology Stack

- **Backend**: Django 5.2
- **Frontend**: Django Templates, Bootstrap 5
- **Database**: SQLite (default)
- **Image Handling**: Pillow

## Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository**

   ```bash
   git init   ----initilize the repository
   git remote add origin https://github.com/yourusername/freelance_platform.git
   git pull origin branch_name
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**

   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

5. **Apply migrations**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser (admin)**

   ```bash
   python manage.py createsuperuser
   ```

7.  **Run the development server**

   ```bash
   python manage.py runserver
   ```

8. **Access the website**

    Open your browser and go to http://127.0.0.1:8000/

## Project Structure

```
freelance_platform/
├── freelance_platform/    # Main project settings
├── users/                 # User authentication and dashboard
├── profiles/              # Freelancer profiles and search
├── messaging/             # Messaging system
├── templates/             # HTML templates
├── static/                # Static files (CSS, JS)
├── media/                 # User-uploaded files
├── add_skills.py          # Script to add initial skills
├── generate_test_data.py  # Script to generate test data
└── manage.py              # Django management script
```

## Test Users

If you've run the `generate_test_data.py` script, you can use these test accounts:

### Freelancers
- Username: test_freelancer_1, Password: password123
- Username: test_freelancer_2, Password: password123
- Username: test_freelancer_3, Password: password123
- Username: test_freelancer_4, Password: password123
- Username: test_freelancer_5, Password: password123

### Employers
- Username: test_employer_1, Password: password123
- Username: test_employer_2, Password: password123
- Username: test_employer_3, Password: password123

## Admin Interface

Access the admin interface at http://127.0.0.1:8000/admin/ using the superuser credentials you created.

## Customization

### Adding Skills

You can add more skills by:

1. Accessing the admin interface
2. Going to Profiles > Skills
3. Adding new skills

Or by modifying the `add_skills.py` script.

### Styling

The platform uses Bootstrap 5 for styling. You can customize the appearance by:

1. Modifying the CSS in the `static` directory
2. Editing the templates in the `templates` directory


## Acknowledgements

- Bootstrap for the frontend framework
- Django for the backend framework
- Font Awesome for icons
