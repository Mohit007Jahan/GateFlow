@echo off
chcp 65001 >nul
title GateFlow 2.0 Ultimate Launcher
color 0A
cls
echo =================================================================
echo                 GateFlow 2.0 Ultimate Launcher
echo       Interactive Digital Logic and Computer Architecture Suite
echo =================================================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not added to your system PATH!
    echo.
    echo To fix this:
    echo 1. Download and install Python 3.8+ from https://www.python.org/
    echo 2. IMPORTANT: Check the box "Add Python to PATH" during installation.
    echo.
    pause
    exit /b
)

echo [OK] Python detected successfully! Checking required dependencies...
echo.

:: Check and auto-install customtkinter
python -c "import customtkinter" >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Installing 'customtkinter' library...
    pip install customtkinter
    echo [OK] CustomTkinter installed!
)

:: Check and auto-install Pillow
python -c "import PIL" >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Installing 'Pillow' library for canvas image export...
    pip install Pillow
    echo [OK] Pillow installed!
)

echo [OK] All required packages are ready!
echo.
echo Launching GateFlow 2.0... Please wait...
echo =================================================================
echo.

:: Launch GateFlow GUI application
python GateFlow.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] GateFlow encountered an error or was closed abruptly.
    pause
)
