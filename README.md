# Kivy + Flask Form Manager

A cross-platform desktop application built with **Kivy** (GUI) and **Flask** (backend). Guests submit contact forms through the Kivy interface; admins log in, view all submissions, and export data as CSV. Data is stored in a **SQLite** database via Flask-SQLAlchemy.

## Use Case

Event registrations, kiosk-style data collection, or any scenario where a standalone desktop app needs a local backend with role-based access. The Kivy frontend acts as a touchscreen-friendly form terminal; the Flask server handles persistence and admin operations.

## Features

- Guest form submission through Kivy GUI (no login required)
- Admin login with PBKDF2-SHA256 password hashing
- Admin dashboard: view all submissions in-app or export as CSV
- REST API backend decoupled from the GUI (can be tested independently with curl/Postman)
- SQLite database — no external database server required

## Tech Stack

| Layer | Tools |
|---|---|
| GUI | Kivy (Python cross-platform) |
| Backend | Flask, Flask-SQLAlchemy |
| Database | SQLite |
| Authentication | werkzeug (PBKDF2-SHA256 hashing) |
| HTTP Client | requests |

## Prerequisites

- Python 3.7 or higher
- Two terminal windows (Flask server must be running before launching the Kivy app)

## Installation

**Server dependencies:**
```bash
pip install flask flask-sqlalchemy werkzeug
```

**Kivy app dependencies:**
```bash
pip install kivy requests
```

## Running

**Step 1 — Start the Flask server** (Terminal 1):
```bash
python server.py
```
Server runs at `http://127.0.0.1:5000`

**Step 2 — Register an admin account** (first time only):
```bash
python app.py
```

**Step 3 — Launch the Kivy app** (Terminal 2):
```bash
python kivy_app.py
```

The Kivy window opens with Home, Form, and Login screens.

## API Endpoints

| Method | Route | Description |
|---|---|---|
| POST | `/register` | Register a new admin user |
| POST | `/login` | Authenticate user, returns role |
| POST | `/submit` | Submit guest form data |
| GET | `/view` | List all form submissions (admin only) |
| GET | `/export` | Download submissions as CSV |

## Project Structure

```
├── kivy_app.py       # Kivy GUI — Home, Form, Login, Admin screens (run this)
├── server.py         # Flask REST API with SQLite backend (run first)
├── app.py            # Admin registration helper script
├── data.csv          # Sample exported form submissions
├── downloaded_data.csv
└── instance/
    └── data.db       # SQLite database (auto-created on first run)
```

## Output & Results

- **Guest submissions**: Stored in `instance/data.db` and viewable in the admin panel
- **CSV export**: Triggered from the admin screen, downloads all submissions to `downloaded_data.csv`

## Notes

- The Flask server **must be started before** launching the Kivy app — the app makes HTTP requests to `localhost:5000` on startup
- The `instance/data.db` file is created automatically on first run; delete it to reset all data
- Kivy window size and layout can be adjusted in `kivy_app.py`
