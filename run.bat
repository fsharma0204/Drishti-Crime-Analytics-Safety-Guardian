@echo off
title DRISHTI - Crime Analytics ^& Civic Safety Guardian
color 0B

echo ===============================================================================
echo            DRISHTI: Civic Safety Guardian ^& Crime Analytics Platform
echo                    Autonomous Delhi NCR Telemetry System
echo ===============================================================================
echo.

:: 1. Verify Python Installation
python --version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [ERROR] Python is not installed or not found in your system PATH!
    echo Please download and install Python 3.10+ from: https://www.python.org/
    echo CRITICAL: Ensure you check the box: "Add python.exe to PATH" during install.
    echo.
    pause
    exit /b 1
)

:: 2. Check if Django is installed; if not, install all dependencies
python -c "import django" >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo [INFO] First-time setup: Installing required dependencies...
    pip install -r requirements.txt
)

:: 3. Verify Database
echo [INFO] Checking database and models...
python manage.py migrate --noinput >nul 2>&1

:: 4. Automatically open default browser after 2 seconds
start "" cmd /c "timeout /t 2 /nobreak >nul & start http://127.0.0.1:8000/"

:: 5. Launch Drishti Server
echo.
echo ===============================================================================
echo   [READY] SERVER STARTED AT: http://127.0.0.1:8000/
echo   Opening browser automatically...
echo   Press Ctrl+C or close this window to stop the server.
echo ===============================================================================
echo.

python manage.py runserver 127.0.0.1:8000

pause











