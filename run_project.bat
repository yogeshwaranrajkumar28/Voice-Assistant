@echo off
echo ================================
echo   Starting AI Assistant Project
echo ================================

:: (Optional) Activate virtual environment if you have one
:: call venv\Scripts\activate

:: Navigate to project folder (update path if needed)
cd /d "%~dp0"

:: Run the Flask app
python app.py

pause
