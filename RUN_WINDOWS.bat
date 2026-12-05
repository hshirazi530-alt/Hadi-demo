@echo off
cd /d "%~dp0"
echo === HazhirMarket Clean Edition - One-Click Windows Launcher ===

if not exist ".venv\Scripts\python.exe" (
    echo Creating Python virtual environment...
    python -m venv .venv
    if errorlevel 1 (
        echo [ERROR] Python not found in PATH. Please install Python 3.11+ and try again.
        pause
        exit /b 1
    )
)

call ".venv\Scripts\activate.bat"
python -c "import django" 2>nul
if errorlevel 1 (
    echo Installing requirements...
    pip install -r requirements.txt
)

echo Running migrations...
python manage.py migrate
if errorlevel 1 ( pause & exit /b 1 )

echo Seeding store + subscription plans...
python manage.py seed_hazhir_clean

echo Running automated tests...
python manage.py test
if errorlevel 1 ( pause & exit /b 1 )

echo Opening http://127.0.0.1:8000/ in your browser...
start "" http://127.0.0.1:8000/
python manage.py runserver
pause
