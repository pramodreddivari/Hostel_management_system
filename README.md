# Hostel Management Project

This is a Django web application for hostel management. This README explains how to unzip, set up, and run the project on a Windows laptop.

## What the friend needs on their laptop

- Windows PC
- Python 3.10 or Python 3.11 installed
- PowerShell or Command Prompt
- Internet access for downloading Python and installing packages

## Files in the ZIP archive

After extraction, the folder should contain:

- `Hostel_Management-main/`
- `README.md`
- `requirements.txt`
- `manage.py`

Inside `Hostel_Management-main/` there is the Django app source code and another `requirements.txt` file.

## Step 1: Unzip the ZIP file

1. Right-click the ZIP file (`Hostel_Management-main.zip`).
2. Choose `Extract All...` or use `7-Zip > Extract Here`.
3. Open the extracted folder `Hostel_Management-main`.

## Step 2: Install Python

1. Download Python 3.10 or 3.11 from https://www.python.org/downloads/windows/
2. Install Python.
3. During installation, check `Add Python to PATH`.

## Step 3: Open PowerShell

1. Press `Win + X` and select `Windows PowerShell`.
2. Or search `PowerShell` in the Windows search box.

## Step 4: Go to the project folder

In PowerShell, run:

```powershell
cd "C:\Users\<your-user>\Downloads\Hostel_Management-main"
```

Replace `<your-user>` with your Windows username.

## Step 5: Create a virtual environment

Run:

```powershell
python -m venv venv
```

This creates a folder named `venv` for Python dependencies.

## Step 6: Activate the virtual environment

Run:

```powershell
.\venv\Scripts\Activate
```

If activation works, the prompt will change to show `(venv)`.

## Step 7: Install required packages

Run:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

This installs the Python packages needed by the project.

## Step 8: Run Django database migrations

Run:

```powershell
python manage.py migrate
```

This creates the SQLite database tables used by the app.

## Step 9: Start the local server

Run:

```powershell
python manage.py runserver
```

PowerShell will show a message like:

```
Starting development server at http://127.0.0.1:8000/
```

## Step 10: Open the website in a browser

Open this URL in a browser:

```
http://127.0.0.1:8000/
```

## Important notes

- This project uses SQLite, so no separate database installation is required for basic setup.
- If package installation fails, make sure Python is installed and the virtual environment is active.
- If Windows gives a permission error, close PowerShell and reopen it as administrator.
- Use the root project folder containing `manage.py` and `requirements.txt` for all commands.

## If there is an error with `pip install`

- Make sure the virtual environment is active.
- Run `python --version` to confirm Python 3.10 or 3.11 is installed.
- Run `pip --version` to confirm pip is available.

## Quick command list

```powershell
cd "C:\Users\<your-user>\Downloads\Hostel_Management-main"
python -m venv venv
.\venv\Scripts\Activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Ready to use

After running the server, open `http://127.0.0.1:8000/` in a browser to use the hostel management app.
