@echo off
REM AI Interview Analyzer - Windows Installation Script

echo ========================================
echo  AI Interview Analyzer Setup
echo ========================================
echo.

echo Step 1: Creating virtual environment...
python -m venv .venv
call .venv\Scripts\activate.bat

echo.
echo Step 2: Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Step 3: Installing requirements (this may take 5-10 minutes)...
pip install -r requirements.txt

echo.
echo Step 4: Creating .env file from template...
if exist .env (
    echo .env file already exists. Skipping...
) else (
    copy .env.example .env
    echo Created .env file. Please edit it with your email credentials!
)

echo.
echo ========================================
echo  Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Edit .env file with your email credentials
echo 2. Run: .venv\Scripts\activate
echo 3. Run: python -m uvicorn backend.main:app --reload
echo 4. Open: http://127.0.0.1:8000
echo.
pause
