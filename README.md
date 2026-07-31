# 🚑 LifeLink – Intelligent Emergency Response & Rescue Platform

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Django](https://img.shields.io/badge/Django-6.0-green)
![Django REST Framework](https://img.shields.io/badge/DRF-REST-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

LifeLink is a modern Emergency Response and Rescue Platform that enables citizens to report emergencies instantly while providing responders and emergency agencies with a centralized command center for managing incidents in real time.

The project combines Django, Django REST Framework, AJAX-powered dashboards, role-based authentication, and intelligent dispatch architecture to simulate a real-world emergency management system.

---

# ✨ Features

## 👤 Citizen Features

- Secure Registration & Login
- User Profile Management
- One-click SOS Reporting
- GPS Location Support
- Emergency History
- Real-time Alert Tracking
- View Nearby Emergency Facilities
- Dashboard Analytics
- AJAX-powered Interface

---

## 🚓 Responder Features

- Emergency Command Center
- Live Alert Dashboard
- Accept Emergency Requests
- Resolve Emergencies
- Assign Agencies
- Facility Management
- User Management
- Dashboard Statistics
- Intelligent Dispatch (Architecture Ready)

---

## 🏥 Agency Features

- Agency Management
- Multiple Agency Types
- Contact Information
- Dispatch Rules
- Automatic Assignment Ready

---

# 🚨 Emergency Types

- Medical Emergency
- Fire Outbreak
- Crime / Robbery
- Road Accident
- Flood
- Building Collapse
- Violence
- Other Emergencies

---

# 🧠 Intelligent Dispatch System

LifeLink is designed around an intelligent dispatch engine.

Instead of manually assigning every emergency, the system supports automatic routing using Dispatch Rules.

Example:

Medical Emergency
↓
Hospital

Road Accident
↓
FRSC + Hospital

Fire
↓
Fire Service

Crime
↓
Police

Future versions will automatically dispatch the nearest available agency using GPS coordinates.

---

# 🏗 Project Structure

```
lifelink_api/

│
├── agencies/
├── alert/
├── dashboard/
├── dispatch/
├── facilities/
├── users/
│
├── templates/
├── static/
├── media/
│
├── manage.py
├── pyproject.toml
└── README.md
```

---

# ⚙ Technologies Used

- Python 3.14
- Django 6
- Django REST Framework
- SQLite (Development)
- PostgreSQL (Production Ready)
- Bootstrap 5
- Font Awesome
- AJAX
- HTML5
- CSS3
- JavaScript
- uv Package Manager

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/Studio3launchpad/LifeLink_Backend
git clone https://github.com/Sulaimonadesope/Capstone_project_CLAN-1_-lifelink-api-

cd LifeLink
```

---

## Install uv

If you don't already have uv installed:

```bash
pip install uv
```

or

```bash
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

---

## Create Virtual Environment

```bash
uv venv
```

Activate

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

---

## Install Dependencies

```bash
uv sync
```

---

## Environment Variables

Create

```
.env
```

Example

```env
SECRET_KEY=my_secret_key

DEBUG=True

ALLOWED_HOSTS=127.0.0.1,localhost
```

---

## Run Migrations

```bash
uv run python manage.py migrate
```

---

## Create Superuser

```bash
uv run python manage.py createsuperuser
```

---

## Collect Static Files

```bash
uv run python manage.py collectstatic
```

---

## Start Development Server

```bash
uv run python manage.py runserver
```

Visit

```
http://127.0.0.1:8000/
```

---

# REST API

LifeLink exposes RESTful APIs for integration.

Examples include

```
POST /api/alerts/

GET /api/facilities/

POST /api/users/

PATCH /api/alerts/<id>/
```

Swagger/OpenAPI support can be enabled.

---

# User Roles

## Citizen

- Submit SOS
- View Alerts
- Track Progress
- Edit Profile

---

## Responder

- View Dashboard
- Accept Alerts
- Resolve Alerts
- Assign Agencies

---

## Administrator

- Manage Users
- Manage Facilities
- Manage Agencies
- Configure Dispatch Rules

---

# Screenshots

Add screenshots here

Landing Page

Citizen Dashboard

Responder Dashboard

SOS Page

Emergency Details

Agency Assignment

---

# Future Improvements

- Automatic Agency Dispatch
- GPS Distance Calculation
- WebSocket Live Tracking
- Push Notifications
- SMS Notifications
- Email Notifications
- AI Emergency Classification
- Route Optimization
- Heat Maps
- Analytics Dashboard
- Responder Availability
- Multi-Agency Dispatch
- Mobile Application
- Offline Mode

---

# Development Commands

Run Server

```bash
uv run python manage.py runserver
```

Create App

```bash
uv run python manage.py startapp app_name
```

Make Migrations

```bash
uv run python manage.py makemigrations
```

Migrate

```bash
uv run python manage.py migrate
```

Create Superuser

```bash
uv run python manage.py createsuperuser
```

Open Django Shell

```bash
uv run python manage.py shell
```

Collect Static Files

```bash
uv run python manage.py collectstatic
```

Run Tests

```bash
uv run python manage.py test
```

Install New Package

```bash
uv add package_name
```

Update Dependencies

```bash
uv sync
```

Freeze Dependencies

```bash
uv export --format requirements-txt > requirements.txt
```

---

# Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

# License

This project is licensed under the MIT License.

---

# Author

**Adesope Sulaimon Adetunji**

Backend Developer | Cybersecurity Enthusiast | Django Developer

GitHub:
https://github.com/YOUR_USERNAME

LinkedIn:
https://linkedin.com/in/YOUR_PROFILE

---

## ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub.