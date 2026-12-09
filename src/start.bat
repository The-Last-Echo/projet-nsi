@echo off
setlocal
cd /d "%~dp0"

python --version >nul 2>&1
if errorlevel 1 (
    echo Python n'est pas installe ou n'est pas ajoute au PATH.
    pause
    exit /b 1
)

python game.py
if errorlevel 1 pause
