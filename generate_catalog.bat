@echo off
setlocal
cd /d "%~dp0"
echo ==================================================
echo N1 DESIGN SG - Product Catalog Generator
echo ==================================================
echo.
echo Checking Python and installing required Excel reader...
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 -m pip install --user openpyxl
    if errorlevel 1 goto INSTALL_FAILED
    py -3 generate_catalog.py
    if errorlevel 1 goto GENERATE_FAILED
) else (
    where python >nul 2>nul
    if errorlevel 1 goto PYTHON_MISSING
    python -m pip install --user openpyxl
    if errorlevel 1 goto INSTALL_FAILED
    python generate_catalog.py
    if errorlevel 1 goto GENERATE_FAILED
)
echo.
echo Catalog updated successfully.
echo Open index.html to preview, or upload the project folder to Netlify.
echo.
pause
exit /b 0

:INSTALL_FAILED
echo.
echo ERROR: Could not install openpyxl.
echo Please check your internet connection and Python/pip installation.
echo You can manually run: py -3 -m pip install --user openpyxl
pause
exit /b 1

:GENERATE_FAILED
echo.
echo ERROR: Catalog generation failed. Read the Python error above.
pause
exit /b 1

:PYTHON_MISSING
echo.
echo ERROR: Python 3 was not found.
echo Install Python 3 from https://www.python.org/downloads/
echo During installation, tick "Add Python to PATH".
pause
exit /b 1
