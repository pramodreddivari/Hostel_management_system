# Hostel Management Project

A Django-based web application for managing hostels: students, rooms, wardens, fees, notices and complaints.

**Repository layout**
- `manage.py` — top-level Django manage script
- `Hostel_Management-main/` — Django project and apps
- `requirements.txt` — Python dependencies
- `README.md` — this file

**Tech stack**
- Python 3.10 / 3.11
- Django 4.x (project created with Django 5.x settings style but requirements pin to Django 4.1.3)
- SQLite (default) — optional MySQL/Postgres via env config
- Frontend: Django templates + Bootstrap (crispy-bootstrap5)
- Storage: local `media/` for uploaded files

Features
- Admin site for managing models and data
- Student registration and login
- Warden and admin dashboards
- Room assignment and vacancy listing
- Fee management and PDF reporting
- Complaints and notices CRUD

Prerequisites
- Windows, Python 3.10 or 3.11
- PowerShell or cmd
- Internet to install dependencies

Quick setup (tested on Windows)

1. Open PowerShell and change to project folder:

```powershell
cd "C:\Users\<your-user>\Downloads\Hostel_Management-main"
```

2. Create and activate a virtualenv:

```powershell
python -m venv .venv
.venv\Scripts\Activate
```

3. Upgrade pip and install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

4. Create or update environment variables (optional):

- Create a `.env` file at the project root to override defaults. Supported vars:
	- `DJANGO_SECRET_KEY` — secret key
	- `DJANGO_DEBUG` — `True` or `False`
	- `DJANGO_ALLOWED_HOSTS` — comma-separated hosts
	- `DATABASE_ENGINE` — `sqlite` (default) or `mysql`
	- `DATABASE_*` — name/user/password/host/port when using MySQL

5. Run migrations and start the server:

```powershell
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

6. Open the app in your browser:

```
http://127.0.0.1:8000/
```

Useful commands and notes
- Create a superuser to access Django admin:

```powershell
python manage.py createsuperuser
```

- Collect static files (if deploying):

```powershell
python manage.py collectstatic
```

- The project uses local `media/` for file uploads. Ensure `MEDIA_ROOT` is writable.

Running tests (if tests exist):

```powershell
python manage.py test
```

Security & deployment notes
- Do not run with `DEBUG=True` in production. Use a proper `SECRET_KEY`.
- For production use a real DB (Postgres/MySQL) and configure `DATABASE_ENGINE`.
- Serve static files with a CDN or web server (e.g., WhiteNoise, nginx).

Contributing
- Fork the repo, create a branch, make changes, and open a pull request.

Support
- If you see issues installing dependencies, confirm your Python version with `python --version` and that the virtualenv is active.

Files updated
- For code and configuration, check the Django project in `Hostel_Management-main/`.

Enjoy — open [README.md](README.md) for these instructions anytime.
