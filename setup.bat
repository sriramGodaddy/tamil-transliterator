@echo off
echo ============================================
echo  Tamil Script Transliterator - Setup
echo ============================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo Please install Python 3.8+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo [1/2] Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created.
) else (
    echo Virtual environment already exists.
)

echo.
echo [2/2] Installing dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt
echo.

:: Check for .env file
if not exist ".env" (
    echo ============================================
    echo  IMPORTANT: API Key Setup
    echo ============================================
    echo.
    echo No .env file found. Creating one from template...
    copy .env.example .env
    echo.
    echo Please edit .env and add your Anthropic API key.
    echo Get your key at: https://console.anthropic.com/
    echo.
)

echo ============================================
echo  Setup complete!
echo  Run "run.bat" to start the application.
echo ============================================
pause
