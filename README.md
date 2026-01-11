# 🚀 Rocket Simulation

A 3D rocket launch simulation built with Python, Pygame, and OpenGL. Experience realistic rocket staging, capsule control, and asteroid dodging in space!

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![OpenGL](https://img.shields.io/badge/OpenGL-GLUT-green)
![Pygame](https://img.shields.io/badge/Pygame-2.5+-red)

---

## 📸 Screenshots

### Rocket Launch
![Rocket Launch](screenshots/Screenshot%202026-01-11%20191500.png)

### Space Capsule Navigation
![Space Capsule](screenshots/Screenshot%202026-01-11%20191620.png)

### Asteroid Field Gameplay
![Asteroid Field](screenshots/Screenshot%202026-01-11%20191740.png)

---

## 🎮 Features

- **Multi-stage Rocket Launch** - Realistic staging with detachable components
- **Capsule Control** - Fly through space with full control after separation
- **Asteroid Field** - Navigate through dangerous asteroid obstacles
- **Dynamic Environment** - Transition from ground to space with atmospheric effects
- **Earth View** - Stunning view of Earth from orbit
- **Health System** - Survive asteroid collisions
- **Proximity Warning** - Visual alerts when asteroids are nearby

---

## 📋 Requirements

- **Python 3.8+**
- **Pygame** - Game engine and window management
- **PyOpenGL** - 3D graphics rendering

---

## 🔧 Quick Setup

### Option 1: Run Setup Script (Recommended)

**Double-click `setup.bat`** or run in Command Prompt:
```cmd
setup.bat
```

Then run the simulation:
```cmd
run.bat
```

### Option 2: PowerShell
```powershell
.\setup.ps1
python main.py
```

### Option 3: Manual Installation
```cmd
pip install -r requirements.txt
python main.py
```

---

## 🎮 Controls

| Key | Action |
|-----|--------|
| `SPACE` | Launch rocket / Thrust up (in space) |
| `1` | Detach Stage 1 (booster) |
| `2` | Detach Stage 2 and activate capsule |
| `W/A/S/D` | Move capsule (forward/left/back/right) |
| `Z` | Move capsule down |
| `SHIFT` | Speed boost (hold for increasing speed) |
| `←/→` | Orbit camera left/right |
| `↑/↓` | Zoom camera in/out |
| `R` | Reset simulation |
| `F11` | Borderless fullscreen |
| `F12` | True fullscreen |
| `ESC` | Exit game |

---

## 🎯 How to Play

1. **Launch** - Press `SPACE` to ignite the rocket
2. **Stage 1 Separation** - Press `1` when ready to detach the first stage
3. **Stage 2 & Capsule** - Press `2` to release the capsule into orbit
4. **Navigate Space** - Use `WASD` to dodge asteroids
5. **Survive** - Keep your health above zero!

---

## 📁 Project Structure

```
GRAPHICSPRJ/
├── main.py              # Main entry point
├── setup.bat            # Windows setup script
├── run.bat              # Quick run script
├── setup.ps1            # PowerShell setup script
├── requirements.txt     # Python dependencies
├── README.md            # This file
└── simulation/          # Simulation modules
    ├── __init__.py
    ├── camera.py        # Camera control
    ├── rocket.py        # Rocket and Capsule classes
    ├── asteroid.py      # Asteroid field
    ├── effects.py       # Visual effects (thrusters, stars)
    ├── environment.py   # Ground, mountains, planets
    └── utils.py         # Utility functions
```

---

## 🛠️ Troubleshooting

### "Python is not recognized"
- Install Python from [python.org](https://www.python.org/downloads/)
- Check "Add Python to PATH" during installation

### "No module named pygame" or "OpenGL"
- Run `setup.bat` or manually install:
  ```cmd
  pip install pygame PyOpenGL PyOpenGL-accelerate
  ```

### Black screen or graphics issues
- Make sure your graphics drivers are updated
- Try running in windowed mode first

---

## 📝 License

This project was created for educational purposes.

---

Enjoy your space adventure! 🌌
