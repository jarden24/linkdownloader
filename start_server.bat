@echo off
echo ========================================
echo Video Downloader Server
echo ========================================
echo.
echo Checking Python installation...
python --version
if errorlevel 1 (
    echo Python not found! Please install Python 3.7 or higher.
    pause
    exit /b 1
)

echo.
echo Installing/updating dependencies...
python -m pip install -r requirements.txt

echo.
echo Starting server...
echo Open http://localhost:5000 in your browser
echo Press Ctrl+C to stop the server
echo.
python app.py

pause

