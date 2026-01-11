@echo off
REM ============================================
REM   Rocket Simulation - Setup Script
REM   For Windows
REM ============================================

echo.
echo ============================================
echo    ROCKET SIMULATION - SETUP INSTALLER
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.8+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo [OK] Python found!
python --version
echo.

REM Upgrade pip
echo [1/3] Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install dependencies
echo [2/3] Installing required packages...
python -m pip install pygame PyOpenGL PyOpenGL-accelerate
echo.

REM Verify installations
echo [3/3] Verifying installation...
echo.

python -c "import pygame; print(f'[OK] Pygame {pygame.version.ver}')" 2>nul
if errorlevel 1 (
    echo [ERROR] Pygame installation failed!
    pause
    exit /b 1
)

python -c "import OpenGL; print(f'[OK] PyOpenGL installed')" 2>nul
if errorlevel 1 (
    echo [ERROR] PyOpenGL installation failed!
    pause
    exit /b 1
)

echo.
echo ============================================
echo    SETUP COMPLETE!
echo ============================================
echo.
echo To run the simulation:
echo   python main.py
echo.
echo OR double-click: run.bat
echo.
echo Controls:
echo   SPACE      - Launch rocket / Thrust (in space)
echo   1          - Detach Stage 1
echo   2          - Detach Stage 2 and activate capsule
echo   WASD       - Move capsule in space
echo   Z          - Move down
echo   SHIFT      - Speed boost (hold)
echo   Arrow Keys - Camera orbit
echo   R          - Reset simulation
echo   F11        - Borderless fullscreen
echo   F12        - True fullscreen
echo   ESC        - Exit
echo.
pause
