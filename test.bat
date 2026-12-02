@echo off
title DRISHTI - Automated Test Suite (22 Tests)
color 0A

echo ===============================================================================
echo            DRISHTI: Automated Test Suite (22 Unit & System Tests)
echo ===============================================================================
echo.

python manage.py test crime_dashboard safe_trip demo_mode

echo.
echo ===============================================================================
pause
