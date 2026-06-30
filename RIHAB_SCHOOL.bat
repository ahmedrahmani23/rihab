@echo off
title RIHAB SCHOOL - Mode local
cd /d "%~dp0backend"
if not exist venv (
    python -m venv venv
    call venv\Scripts\activate
    pip install -r requirements.txt
    pip install pywebview
) else (
    call venv\Scripts\activate
)
python desktop.py
