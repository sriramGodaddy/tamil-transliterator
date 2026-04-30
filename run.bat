@echo off
echo ============================================
echo  Tamil Script Transliterator
echo ============================================
echo.

:: Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
) else (
    echo WARNING: Virtual environment not found.
    echo Run setup.bat first, or dependencies must be installed globally.
    echo.
)

:: Check for .env file
if not exist ".env" (
    echo WARNING: .env file not found. Make sure ANTHROPIC_API_KEY is set.
    echo.
)

echo Starting Streamlit app...
echo The app will open in your browser at http://localhost:8501
echo Press Ctrl+C to stop the server.
echo.
streamlit run app.py
