@echo off
REM Calisto Coffee Shop - Run Script
REM This script will set up and run the Flask application

echo ========================================
echo   CALISTO COFFEE SHOP - STARTUP
echo ========================================
echo.

REM Check if Python is installed
py --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python 3.7+ from https://www.python.org/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo [1] Python found
py --version
echo.

REM Check if venv exists, if not create it
if not exist "venv" (
    echo [2] Creating virtual environment...
    py -m venv venv
    echo     Virtual environment created
    echo.
)

REM Activate virtual environment
echo [3] Activating virtual environment...
call venv\Scripts\activate.bat
echo     Virtual environment activated
echo.

REM Install/upgrade dependencies
echo [4] Installing dependencies...
pip install -r requirements.txt
echo     Dependencies installed
echo.

REM Run the Flask app
echo [5] Starting Calisto Coffee Shop...
echo ========================================
echo.
echo Opening at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
py app.py
pause