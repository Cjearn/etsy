@echo off
setlocal

:: ANSI Color Codes
set "RED=[91m"
set "WHITE=[97m"
set "ORANGE=[38;5;208m"
set "GREEN=[92m"
set "RESET=[0m"

echo  [38;5;208m================================================== [0m
echo  [97m      Welcome to Team Crazy SEO Rank Platform       [0m
echo  [38;5;208m================================================== [0m
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo  [91m[ERROR] Python is not installed or not in your PATH. [0m
    echo Please install Python from https://www.python.org/downloads/ and check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

:: Check if virtual environment exists
if not exist "venv\Scripts\activate.bat" (
    echo  [97m[INFO] Creating virtual environment... [0m
    python -m venv venv
    if %errorlevel% neq 0 (
        echo  [91m[ERROR] Failed to create virtual environment. [0m
        pause
        exit /b 1
    )
)

:: Activate Virtual Environment
echo  [97m[INFO] Activating virtual environment... [0m
call venv\Scripts\activate.bat

:: Install Requirements
echo  [97m[INFO] Installing/Updating required packages... [0m
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo  [91m[ERROR] Failed to install requirements. Please check requirements.txt [0m
    pause
    exit /b 1
)

:: Start the Flask app
echo  [92m[SUCCESS] Ready to go! [0m
echo  [97m[INFO] Starting the server... [0m
echo.
echo Leave this window open while using the platform.

:: Open the browser after a short delay to allow Flask to start
start "" http://127.0.0.1:5000

:: Run the app
python app.py

pause
