# Placement Project

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Django](https://img.shields.io/badge/Django-4.x%2B-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

This repository contains a Django-based placement management system for handling student placement activities, job postings, interviews, and related administrative workflows.

## Features
- Student and admin login workflows
- Job posting and placement drive management
- Interview tracking and complaint handling
- Django-based admin panel for managing records

## Project Structure
- Admin/: admin-related views, URLs, and models
- Guest/: guest-facing modules
- myapp/: core application logic and views
- user/: user-related functionality
- Technical/, Interview/, Logical/: additional project modules

## Requirements
- Python 3.8+
- Django
- SQLite (default database)

## Setup Locally
1. Open the project folder
2. Create and activate a virtual environment
3. Install Django if needed
4. Apply migrations
5. Start the development server

### Example
```bash
python -m venv env
source env/bin/activate   # On Windows: env\Scripts\activate
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open: http://127.0.0.1:8000/

## Notes
- The project uses SQLite by default.
- Sensitive files such as credentials and environment variables should not be committed.
- The repository already includes a basic .gitignore for Django projects.

