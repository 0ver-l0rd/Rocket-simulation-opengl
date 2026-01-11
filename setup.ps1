# ============================================
#   Rocket Simulation - PowerShell Setup Script
#   For Windows PowerShell
# ============================================

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "   ROCKET SIMULATION - SETUP INSTALLER" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[OK] $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python is not installed or not in PATH!" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ from https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "Make sure to check 'Add Python to PATH' during installation." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""

# Upgrade pip
Write-Host "[1/3] Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip

Write-Host ""

# Install dependencies
Write-Host "[2/3] Installing required packages..." -ForegroundColor Yellow
python -m pip install pygame PyOpenGL PyOpenGL-accelerate

Write-Host ""

# Verify installations
Write-Host "[3/3] Verifying installation..." -ForegroundColor Yellow
Write-Host ""

try {
    $result = python -c "import pygame; print(f'Pygame {pygame.version.ver}')" 2>&1
    Write-Host "[OK] $result" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Pygame installation failed!" -ForegroundColor Red
}

try {
    $result = python -c "import OpenGL; print('PyOpenGL installed')" 2>&1
    Write-Host "[OK] $result" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] PyOpenGL installation failed!" -ForegroundColor Red
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Green
Write-Host "   SETUP COMPLETE!" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green
Write-Host ""
Write-Host "To run the simulation:" -ForegroundColor Cyan
Write-Host "  python main.py" -ForegroundColor White
Write-Host ""
Write-Host "OR double-click: run.bat" -ForegroundColor Cyan
Write-Host ""
Write-Host "Controls:" -ForegroundColor Yellow
Write-Host "  SPACE      - Launch rocket / Thrust (in space)"
Write-Host "  1          - Detach Stage 1"
Write-Host "  2          - Detach Stage 2 and activate capsule"
Write-Host "  WASD       - Move capsule in space"
Write-Host "  Z          - Move down"
Write-Host "  SHIFT      - Speed boost (hold)"
Write-Host "  Arrow Keys - Camera orbit"
Write-Host "  R          - Reset simulation"
Write-Host "  F11        - Borderless fullscreen"
Write-Host "  F12        - True fullscreen"
Write-Host "  ESC        - Exit"
Write-Host ""

Read-Host "Press Enter to exit"
