# Daymark

A personal Django planner for one local user. SQLite stores tasks in db.sqlite3. Dates use Indian Standard Time. The dashboard tracks overall progress even while searching or filtering.

## Windows

Install Python 3.12–3.14 with pip, extract the ZIP and double-click Start.bat. Internet access is required for the first installation. Open http://127.0.0.1:8000/ when the server starts. Stop with Ctrl+C.

## Manual setup

From the folder containing manage.py, run these commands in a Python virtual environment.

    python -m pip install -r requirements.txt
    python manage.py test planner
    python manage.py migrate
    python manage.py runserver

## Demonstration

Load examples on the empty dashboard or select New task. Click a circle to complete or reopen a task. Select a title to view notes, edit or delete. Press Enter to search. Today, Upcoming and Overdue show open tasks only.

## Code guide

- planner/models.py defines the Task table.
- planner/urls.py maps addresses to handlers in views.py.
- planner/views.py validates input with ModelForm and queries SQLite through Django's ORM.
- planner/templates and planner/static contain the interface.

Local development only. Everyone accessing the server shares one list. Debug mode is enabled. Keep the server on localhost and back up db.sqlite3 before moving the project.
