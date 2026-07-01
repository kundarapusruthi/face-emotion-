@echo off
REM Face Emotion Recognition - Run Script for Windows

echo ==========================================
echo Face Emotion Recognition - Starting Server
echo ==========================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Virtual environment not found. Creating one...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if requirements are installed
if not exist "venv\Lib\site-packages\django" (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo.
)

REM Run migrations
echo Running database migrations...
python manage.py migrate
echo.

REM Start the development server
echo Starting Django development server...
echo Server will be available at: http://127.0.0.1:8000
echo Press Ctrl+C to stop the server
echo.
python manage.py runserver

pause
