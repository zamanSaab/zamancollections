# Zaman Collection E-Commerce Website

A Django-based e-commerce website for Zaman Collection, featuring unstitched clothing from various brands.

## Features

- Configuration-driven business information
- Product catalog with categories and brands
- Shopping cart functionality
- Admin interface for managing products and orders
- Bootstrap-based responsive design
- RESTful API (upcoming)

## Technical Stack

- Django (Latest LTS)
- SQLite (Development) / PostgreSQL (Production)
- Django REST Framework
- Bootstrap
- Whitenoise for static files

## Setup

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```

3. Activate the virtual environment:
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - Unix/macOS:
     ```bash
     source .venv/bin/activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file in the project root with the following content:
   ```
   DJANGO_SECRET_KEY=your-secret-key
   DJANGO_DEBUG=True
   DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
   STRIPE_PUBLIC_KEY=your-stripe-public-key
   STRIPE_SECRET_KEY=your-stripe-secret-key
   STRIPE_WEBHOOK_SECRET=your-stripe-webhook-secret
   ```

6. Apply migrations:
   ```bash
   python manage.py migrate
   ```

7. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

8. Run the development server:
   ```bash
   python manage.py runserver
   ```

## Project Structure

- `core/` - Main application directory
  - `models.py` - Database models
  - `views.py` - View functions
  - `admin.py` - Admin interface customization
  - `urls.py` - URL routing
  - `context_processors.py` - Template context processors

- `templates/` - HTML templates
  - `base.html` - Base template
  - `core/` - Application templates

- `static/` - Static files (CSS, JS, images)
- `media/` - User-uploaded files
- `requirements.txt` - Project dependencies

## Configuration

All business-specific information is managed through the Django Admin interface:
- Business name, contact details, and branding
- Categories and brands
- Products and variants
- Orders and cart management

## Development

1. Make your changes
2. Create migrations if models are modified:
   ```bash
   python manage.py makemigrations
   ```
3. Apply migrations:
   ```bash
   python manage.py migrate
   ```

## Production Deployment Checklist

1. Update `SECRET_KEY` in `.env`
2. Set `DEBUG=False`
3. Update `ALLOWED_HOSTS`
4. Configure PostgreSQL database
5. Set up static files hosting
6. Configure media files storage (e.g., AWS S3)
7. Set up SSL certificate
8. Configure production web server (e.g., Gunicorn)
9. Set up server monitoring

## License

[MIT License](LICENSE)