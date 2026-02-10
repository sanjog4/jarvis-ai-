@echo off
SETLOCAL EnableDelayedExpansion

echo Checking for Python environment...
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

if not exist ".env" (
    echo [ERROR] .env file missing! Creating a template...
    echo GEMINI_API_KEY=YOUR_KEY_HERE > .env
    echo GROQ_API_KEY=YOUR_KEY_HERE >> .env
    echo AI_PROVIDER=gemini >> .env
    echo [INFO] Please edit .env and add your API keys.
    pause
    exit /b
)

echo Activating virtual environment and installing/verifying requirements...
call venv\Scripts\activate
pip install -r requirements.txt
playwright install

echo Verifying Node.js dependencies...
if not exist "node_modules" (
    echo Installing node modules...
    npm install
)


echo.
echo Starting A.D.A V2...
echo.

:: Fix for the environment path issue observed in some setups
set "PATH=C:\Windows\System32;C:\Windows;C:\Windows\System32\Wbem;%PATH%"

:: Run npm run dev which handles starting both Vite and Electron
:: The backend will be automatically started by Electron's main process
npm run dev

pause
