# CampusCart — Django E-commerce Demo

## Features
- Product listing and product detail pages
- Session-based shopping cart
- User registration, login and logout
- Checkout that records orders (no real payment gateway)
- Order history and Django admin management
- SQLite database

## Setup (Windows / VS Code)
1. Install Python 3.10 or newer.
2. Open this folder in VS Code, then open Terminal.
3. Create and activate a virtual environment:
   - `py -m venv .venv`
   - PowerShell: `.venv\Scripts\Activate.ps1`
4. Install packages: `pip install -r requirements.txt`
5. Create database tables: `py manage.py makemigrations shop` then `py manage.py migrate`
6. Create sample products: `py manage.py seed_products`
7. Create an admin account: `py manage.py createsuperuser`
8. Start: `py manage.py runserver`
9. Open `http://127.0.0.1:8000/`

## Registration URL
Signup, login and logout are included. Visit `/signup/` to create an account.
