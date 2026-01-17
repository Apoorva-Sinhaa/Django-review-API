

# Place Review REST API

A backend-only REST API built using **Django** and **Django REST Framework** that enables users to submit and manage reviews for places such as shops, restaurants, and service providers.

This project focuses on **API design and backend logic**. There is **no frontend**, and all endpoints are tested using **Postman**.

---

## Features

* User registration
* Add or update reviews for places
* Automatic place creation when not already present
* Average rating calculation for each place
* Search places by name and minimum rating
* Place details view with ordered reviews
* User’s own review shown first when applicable

---

## Tech Stack

* Python
* Django
* Django REST Framework
* SQLite
* Postman (for API testing)

---

## How to Run

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## Data Population

Includes a `populate_data.py` script to generate sample users, places, and reviews for testing.

---






