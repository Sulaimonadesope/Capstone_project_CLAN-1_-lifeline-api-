# AGENTS.md — Agent instructions for this repository

Purpose
- Help AI coding agents understand the project layout, how to run/build/test, and conventions.

Quick facts
- Project type: Django REST API (Django 6). See [lifelink_project/settings.py](lifelink_project/settings.py#L1-L200).
- Local Django apps: `users`, `alert`, `facilities`, `dashboard`.
- Database: SQLite at `db.sqlite3` (defined in settings).
- Python requirement: >= 3.14 (see `pyproject.toml`).

Quick start (Windows)
1. Create and activate virtualenv:

   python -m venv .venv
   .venv\Scripts\activate

2. Upgrade pip and install runtime deps listed in `pyproject.toml`:

   python -m pip install -U pip
   python -m pip install djangorestframework djangorestframework-simplejwt drf-spectacular

3. Apply migrations and run the server:

   python manage.py migrate
   python manage.py runserver

4. Run tests:

   python manage.py test

What agents should know (concise)
- Prefer small, focused commits and run `python manage.py test` after behavior changes.
- Configuration and secrets live in `lifelink_project/settings.py`; avoid leaking `SECRET_KEY` in public branches.
- API schema is configured with `drf_spectacular` (see `SPECTACULAR_SETTINGS` in settings).
- Templates and static assets live under `dashboard/templates` and `dashboard/static`.

Where to look first
- App entry points: `users/`, `alert/`, `facilities/`, `dashboard/`.
- URL routing: `lifelink_project/urls.py` and each app's `urls.py`.
- Management commands: `manage.py` for migrations, tests, and runserver.
- Dependency list: `pyproject.toml`.

Common tasks for agents
- Add a migration when changing models: run `python manage.py makemigrations` then `migrate`.
- When adding APIs, update serializers in the app's `serializers.py` and views in `views.py`.
- When touching templates or static files, check `dashboard/templates` and `dashboard/static`.

If you need more context
- Link to repository README: [README.md](README.md)
- Point the human reviewer to `lifelink_project/settings.py` and `pyproject.toml` for environment details.

Next suggested customizations
- Create targeted agent prompts for: API changes, model migrations, and front-end templates.
