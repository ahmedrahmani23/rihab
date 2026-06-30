@echo off
echo ========================================
echo  RIHAB SCHOOL - Build executable local
echo ========================================
cd /d "%~dp0"

if not exist backend\venv (
    echo Creation environnement Python...
    cd backend
    python -m venv venv
    call venv\Scripts\activate
    pip install -r requirements-desktop.txt
    cd ..
)

python build.py
pause
