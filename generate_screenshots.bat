@echo off
echo ============================================================
echo Precision Climate Solutions - Screenshot Generator
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [1/3] Checking for Playwright...
python -c "import playwright" >nul 2>&1
if errorlevel 1 (
    echo Playwright not found. Installing...
    echo.
    pip install playwright
    echo.
    echo Installing Chromium browser...
    playwright install chromium
    echo.
) else (
    echo Playwright is already installed.
)

echo.
echo [2/3] Verifying website files...
if not exist "index.html" (
    echo ERROR: HTML files not found in current directory!
    echo Please run this script from the website folder.
    pause
    exit /b 1
)
echo All HTML files found.

echo.
echo [3/3] Generating screenshots...
echo.
python screenshot_playwright.py

echo.
echo ============================================================
echo Process complete!
echo ============================================================
echo.
if exist "screenshots\" (
    echo Opening screenshots folder...
    explorer screenshots
)
pause
