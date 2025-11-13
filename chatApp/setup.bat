@echo off
echo Setting up PDF Chat App...

REM Check for Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed. Please install Python 3.9 or higher.
    pause
    exit /b 1
)

REM Check for Node.js
node --version >nul 2>&1
if errorlevel 1 (
    echo Node.js is not installed. Please install Node.js 16 or higher.
    pause
    exit /b 1
)

REM Setup Backend
echo.
echo Setting up backend...
cd backend

REM Create virtual environment
echo Creating Python virtual environment...
python -m venv venv
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing Python dependencies...
pip install -r requirements.txt

REM Create uploads directory
if not exist "uploads" mkdir uploads

REM Setup Frontend
echo.
echo Setting up frontend...
cd ..\frontend
call npm install

cd ..

echo.
echo Setup complete!
echo.
echo To start the application:
echo 1. Terminal 1 - Backend:
echo    cd backend
echo    venv\Scripts\activate.bat
echo    python main.py
echo.
echo 2. Terminal 2 - Frontend:
echo    cd frontend
echo    npm run dev
echo.
echo 3. Open http://localhost:3000 in your browser
echo.
pause

