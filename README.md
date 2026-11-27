<h1 align="center">UESS</h1>

<p align="center">
  <strong>University Examination Scheduling System</strong><br>
  A Flask application for managing academic records and generating exam schedules.
</p>

<p align="center">
  <a href="#features">Features</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#configuration">Configuration</a> ·
  <a href="#screenshots">Screenshots</a> ·
  <a href="#development">Development</a>
</p>

<p align="center">
  <img src="docs/screenshots/admin-dashboard.png" alt="UESS administration dashboard" width="900">
</p>

## Overview

UESS brings course records, students, instructors, classrooms, special constraints, and exam scheduling into one web application. Its scheduling module evaluates student conflicts, classroom capacity, and time constraints when assigning exams.

The project uses Flask, Jinja templates, SQLAlchemy, and SQLite. Documentation is in English; the current interface, domain model, and import conventions are in Turkish.

## Features

| Area | Capabilities |
| --- | --- |
| Academic records | Faculties, departments, courses, students, and instructors |
| Classrooms | Capacity and classroom management |
| Scheduling | Automatic exam placement with configurable constraints |
| Special cases | Records for scheduling exceptions and requirements |
| Access control | Administrator, department coordinator, instructor, and student roles |
| Imports | CSV and Excel import workflows |
| Reports | Exam timetable exports to PDF and Excel |

Generated schedules should be reviewed against institutional requirements before publication. The scheduler does not establish that every possible set of constraints has a feasible solution.

## Quick start

Use Python 3.11 or later.

```bash
git clone https://github.com/zeynepzehrakocaturk/UESS.git
cd UESS
python -m venv .venv
```

| Platform | Activate the environment |
| --- | --- |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| macOS / Linux | `source .venv/bin/activate` |

```bash
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` using your editor or the appropriate command:

```bash
# macOS / Linux
cp .env.example .env
```

```powershell
# Windows PowerShell
Copy-Item .env.example .env
```

Set `SECRET_KEY` and `ADMIN_PASSWORD` to your own values, then start the application:

```bash
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). On first startup, database tables and the `admin` account are created. Sign in with the password you configured. There is no shared default administrator password.

The launcher scripts are alternatives after setup: `bash run.sh` on macOS/Linux or `run.bat` on Windows.

## Configuration

The application loads a root `.env` file. Existing process environment variables take precedence.

| Variable | Default | Purpose |
| --- | --- | --- |
| `SECRET_KEY` | Random per process if omitted | Persistent session signing key; configure a long random value |
| `ADMIN_PASSWORD` | None | Required when creating the first administrator; at least 12 characters |
| `ADMIN_EMAIL` | `admin@example.com` | Email for the initial administrator |
| `DATABASE_URL` | SQLite file `universite_sinav.db` in the repository root | SQLAlchemy database URI |
| `FLASK_DEBUG` | `false` | Enable the development debugger explicitly |
| `HOST` | `127.0.0.1` | Development server bind address |
| `PORT` | `5000` | Development server port |
| `SESSION_COOKIE_SECURE` | `false` | Set to `true` when serving through HTTPS |

Changing `ADMIN_PASSWORD` does not reset an existing account. Local database files, uploads, virtual environments, and secrets are excluded from version control.

## Project structure

| Path | Responsibility |
| --- | --- |
| `app.py` | Application setup, blueprints, error handlers, and database initialization |
| `config.py` | Environment, upload, and scheduling settings |
| `algorithms/` | Exam scheduling logic |
| `models/` | SQLAlchemy models and relationships |
| `routes/` | Flask blueprints |
| `templates/` | Jinja page templates |
| `static/` | CSS, JavaScript, logo, and import templates |
| `utils/` | Shared validation and authorization helpers |
| `examples/imports/` | Existing spreadsheet inputs, organized outside the project root |
| `docs/screenshots/` | Application gallery |
| `tests/` | Startup, authentication, and configuration checks |

Import workflows may extract a course code from square brackets in a filename, such as `SınıfListesi[BLM111].xls`. Preserve this naming convention when uploading course rosters. Repository spreadsheets are optional inputs, not files required to start the application.

## Screenshots

<details>
<summary>View the application gallery</summary>

### Sign in

<img src="docs/screenshots/user-login.png" alt="UESS sign-in page" width="800">

### Course management

<img src="docs/screenshots/course-management.png" alt="Course management table" width="800">

### Exam scheduling

<img src="docs/screenshots/exam-scheduling.png" alt="Automatic exam scheduling controls" width="800">

### Exam timetable

<img src="docs/screenshots/exam-timetable.png" alt="Generated exam timetable" width="800">

### Reporting

<img src="docs/screenshots/reporting.png" alt="Report and export controls" width="800">

[Browse all screenshots](docs/screenshots/)

</details>

## Development

```bash
python -m unittest discover -s tests -v
python -m compileall -q app.py config.py algorithms models routes utils
```

The smoke tests use an in-memory SQLite database. They check initial administrator creation, password hashing, access redirects, and error pages; they do not validate the complete scheduling algorithm.

To inspect a local database, run `python veritabani_goruntule.py`.

## Deployment notes

The built-in Flask server is intended for development. Before exposing the application publicly, use a production WSGI server, HTTPS, a persistent session secret, backups, and a deployment-specific security review. Dependency upgrades, broader scheduling tests, and a full internationalized interface remain useful next steps.
