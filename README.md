# Django ITI Training

This repository contains my Django learning journey during the ITI 9-month scholarship.

---

## Day 1 — Project Foundation

- Django project setup and app creation
- MVT architecture (Model - View - Template)
- Trainee model design and database migration
- Full CRUD operations using function-based views
- ModelForm usage for create and update
- URL configuration and routing
- Basic templates for listing, creating, and editing trainees

---

## Day 2 — Project Enhancements

- Template inheritance with base.html (parent template)
- Navbar and shared layout moved to base.html
- All templates updated to extend base.html
- Static files configuration and custom CSS styling
- Image upload field added to Trainee model (ImageField)
- Forms updated to handle file uploads (enctype multipart/form-data)
- Templates updated to display trainee images
- Replaced HttpResponseRedirect with redirect() shortcut
- Registered Trainee model in Django Admin
- UI improvements: clean spacing, minimal design

---

## How to Run

```bash
git clone <repo-url>
cd django_project
pip install django pillow
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

---

## Repository Branches

| Branch | Description |
|--------|-------------|
| `day1` | Project setup, MVT, CRUD with ModelForm |
| `day2` | Template inheritance, static files, image upload, admin |
