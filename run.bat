@echo off
setlocal
cd /d "%~dp0"

if exist ".venv\Scripts\activate.bat" (
    call ".venv\Scripts\activate.bat"
) else if exist "venv\Scripts\activate.bat" (
    call "venv\Scripts\activate.bat"
)

python --version >nul 2>&1
if errorlevel 1 (
    echo Python 3 is required.
    exit /b 1
)

echo Starting UESS. Open http://127.0.0.1:5000 using the default configuration.
python app.py
exit /b %errorlevel%
