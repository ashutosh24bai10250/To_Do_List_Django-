@echo off
cd /d "%~dp0"
if exist .venv\Scripts\python.exe goto run
py -3 -m venv .venv || python -m venv .venv || goto fail
:run
set "P=.venv\Scripts\python.exe"
"%P%" -m pip install -r requirements.txt || goto fail
"%P%" manage.py test planner || goto fail
"%P%" manage.py migrate || goto fail
echo Open http://127.0.0.1:8000/
"%P%" manage.py runserver
:fail
pause
