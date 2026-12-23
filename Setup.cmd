@echo off
setlocal
cd /d "%~dp0" || exit /b 1
py -3 -c "import sys, tkinter; sys.exit(sys.version_info < (3,9))" >nul 2>&1
if errorlevel 1 goto missing
py -3 -B "%~dp0Setup.py"
if errorlevel 1 pause
exit /b
:missing
echo Install Python 3.9 or later from python.org with the Python launcher and Tcl/Tk.
echo If Python is already installed, see README.md for the manual commands.
pause
exit /b 1
