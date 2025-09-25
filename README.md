# Linkedin Django Project

This project is a Django-based web application for managing academic data, including authors, institutions, and papers, with integration to external APIs like OpenAlex and Semantic Scholar.

## Features
- Django REST API for Authors, Institutions, and Papers
- Relational models for academic data
- API endpoints for CRUD operations on authors
- Integration with OpenAlex and Semantic Scholar APIs
- Token authentication and CORS support

## Project Structure
```
linkedin/
├── api_clients/
│   ├── __init__.py
│   └── semantic_scholar_client.py
├── backend/
│   ├── admin.py
│   ├── apps.py
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   └── __init__.py
├── db.sqlite3
├── linkedin/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── manage.py
```

## Setup Instructions
1. Clone the repository and navigate to the project directory.
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/Scripts/activate  # On Windows
   # or
   source .venv/bin/activate      # On Linux/Mac
   ```
3. Install dependencies:
   ```bash
   pip install django djangorestframework django-cors-headers
   ```
4. Apply migrations:
   ```bash
   python manage.py migrate
   ```
5. Run the development server:
   ```bash
   python manage.py runserver
   ```
6. Access the API at: `http://localhost:8000/api/authors/`

## API Endpoints
- `/api/authors/` — CRUD for authors (ModelViewSet)

## External API Clients
- `api_clients/semantic_scholar_client.py`: Functions to fetch paper data from Semantic Scholar

## License
This project is for academic use.
# linkedin
