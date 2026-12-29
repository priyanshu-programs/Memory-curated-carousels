@echo off
rem The only command of carousel-kit. It finds Python and starts _tools\kit.py.
setlocal
set "KIT=%~dp0"
set "PYTHONUTF8=1"
set "PLAYWRIGHT_BROWSERS_PATH=%KIT%.venv\browsers"
set "PY=%KIT%.venv\Scripts\python.exe"
if not exist "%PY%" goto system
"%PY%" -c "import sys" >nul 2>nul
if errorlevel 1 goto system
"%PY%" "%KIT%_tools\kit.py" %*
exit /b %errorlevel%
:system
py -3 -c "import sys; sys.exit(sys.version_info[:2] < (3, 10))" >nul 2>nul
if not errorlevel 1 goto usepy
python -c "import sys; sys.exit(sys.version_info[:2] < (3, 10))" >nul 2>nul
if not errorlevel 1 goto usepython
echo STOP: this computer has no Python 3.10 or newer.
echo Get it from https://www.python.org/downloads/ and tick "Add python.exe to PATH" in the installer.
echo Then close this chat, open the folder again and say "start setup".
exit /b 9
:usepy
py -3 "%KIT%_tools\kit.py" %*
exit /b %errorlevel%
:usepython
python "%KIT%_tools\kit.py" %*
exit /b %errorlevel%
