# Furniture Store Website

A simple furniture store website developed collaboratively by two team members using Django.

## About the Project

This project is an online furniture showcase where visitors can browse furniture, create an account, log in, and send messages through the contact page. Staff users can manage customer profiles and contact messages.

## Features

- Furniture home page and shop page
- Customer registration and login
- Customer profile information
- Contact form
- Staff-only customer management pages
- Staff-only contact message management pages
- Django admin panel
- Furniture images and website styling
- GSAP animations in the interface

> **Note:** The current project provides a furniture showcase and account/contact workflows. A database-backed product catalogue and shopping cart are future improvements.

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- JavaScript
- GSAP

## Project Structure

```text
Furniture/
└── server/
    ├── manage.py
    ├── server/
    │   ├── settings.py
    │   ├── urls.py
    │   ├── asgi.py
    │   └── wsgi.py
    └── products/
        ├── migrations/
        ├── static/
        │   ├── fur1.jpeg
        │   ├── fur2.jpg
        │   ├── ...
        │   └── style1.css
        ├── templates/
        │   ├── welcome.html
        │   ├── mainpage.html
        │   ├── signup.html
        │   ├── login.html
        │   ├── contact.html
        │   └── ...
        ├── admin.py
        ├── forms.py
        ├── models.py
        ├── tests.py
        ├── urls.py
        └── views.py
```

## Requirements

- Python 3.10 or newer
- pip
- A web browser

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/akramraza007/furniture-store-django.git
cd furniture-store-django/server
```

### 2. Create and activate a virtual environment

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
```


### 3. Install dependencies

If the project contains a `requirements.txt` file:

```bash
pip install -r requirements.txt
```

Otherwise, install Django:

```bash
pip install Django
```

### 4. Set up the database

```bash
python manage.py migrate
```

### 5. Create an administrator account

```bash
python manage.py createsuperuser
```

Follow the instructions in the terminal.

### 6. Run the development server

```bash
python manage.py runserver
```

Open the website in your browser:

```text
http://127.0.0.1:8000/
```

Django admin:

```text
http://127.0.0.1:8000/admin/
```

## Main Pages

| Page | URL |
|---|---|
| Home | `/` |
| Welcome | `/welcome/` |
| Shop | `/shop/` |
| Sign up | `/signup/` |
| Login | `/login/` |
| Contact | `/contact/` |
| Django admin | `/admin/` |

Staff management pages:

- `/show/` — customer management
- `/showcont/` — contact message management

## Run Tests

```bash
python manage.py test products
```
---

