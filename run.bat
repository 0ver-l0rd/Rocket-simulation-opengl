@echo off
REM ============================================
REM   Rocket Simulation - Quick Run
REM ============================================

echo Starting Rocket Simulation...
echo.

cd /d "%~dp0"
python main.py

if errorlevel 1 (
    echo.
    echo [ERROR] The simulation encountered an error.
    echo If dependencies are missing, run setup.bat first.
    pause
)
