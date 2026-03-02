# Kivy + Flask Form Manager

A cross-platform desktop application built with **Kivy** (GUI) and **Flask** (backend). Guests can submit contact forms through the Kivy interface; admins can log in, view all submissions, and export data as CSV. Data is stored in a **SQLite** database via Flask-SQLAlchemy.

## Tech Stack

- **Frontend** — Kivy (Python cross-platform GUI)
- **Backend** — Flask, Flask-SQLAlchemy
- **Database** — SQLite
- **Auth** — werkzeug password hashing (PBKDF2-SHA256)

## Project Structure

```
├── kivy_app.py       # Kivy GUI — Home, Form, Login, Admin screens
├── server.py         # Flask REST API with SQLite backend
├── app.py            # Admin registration helper script
├── data.csv          # Exported form submissions
├── downloaded_data.csv
└── instance/
    └── data.db       # SQLite database
```

## API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| POST | `/register` | Register a new user |
| POST | `/login` | Authenticate user, returns role |
| POST | `/submit` | Submit guest form data |
| GET | `/view` | List all form submissions |
| GET | `/export` | Download submissions as CSV |

## Running the App

```bash
# 1. Start the Flask server
pip install flask flask-sqlalchemy werkzeug
python server.py

# 2. In a separate terminal, launch the Kivy app
pip install kivy requests
python kivy_app.py
```
