@echo off
REM Setup script for D6T-32L-01A Thermal Data Viewer
REM Run this from Windows Command Prompt or PowerShell

echo ========================================
echo D6T-32L-01A Thermal Data Viewer Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/4] Python found - checking version...
python --version

echo.
echo [2/4] Installing required packages...
python -m pip install --upgrade pip
python -m pip install jupyter plotly pandas numpy scipy ipywidgets notebook

echo.
echo [3/4] Enabling Jupyter widgets...
python -m jupyter nbextension enable --py widgetsnbextension --sys-prefix

echo.
echo [4/4] Running tests...
python test_data_loader.py

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Launching Jupyter Notebook in your browser...
echo.
echo NOTE: A browser window will open automatically.
echo       Navigate to thermal_viewer.ipynb and click Cell -^> Run All
echo.
echo Press any key to launch...
pause
echo.
echo Starting Jupyter Notebook...
start jupyter notebook
