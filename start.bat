@echo off
REM ---------------------------------------------------------------------------
REM  Student Task Manager - one-click start for Windows.
REM  First run: creates .venv, installs Django, creates the database and the
REM  demo accounts. Every run: applies migrations and starts the server.
REM ---------------------------------------------------------------------------
setlocal
cd /d "%~dp0"

set "PY=python"
where py >nul 2>nul && set "PY=py -3"

if not exist ".venv\Scripts\python.exe" (
  echo [1/4] Creating the virtual environment .venv ...
  %PY% -m venv .venv || goto :error
)
set "VENV_PY=.venv\Scripts\python.exe"

echo [2/4] Installing dependencies ...
"%VENV_PY%" -m pip install --disable-pip-version-check -q -r requirements.txt || goto :error

set "FIRST_RUN=0"
if not exist "db.sqlite3" set "FIRST_RUN=1"

echo [3/4] Preparing the database ...
"%VENV_PY%" manage.py migrate --verbosity 0 || goto :error
if "%FIRST_RUN%"=="1" (
  "%VENV_PY%" manage.py seed_demo || goto :error
)

echo [4/4] Starting the server on http://127.0.0.1:8000/   (press CTRL+C to stop)
echo       Log in as  demo / demo12345   (admin panel: admin / admin12345)
start "" cmd /c "timeout /t 3 >nul & start http://127.0.0.1:8000/"
"%VENV_PY%" manage.py runserver 127.0.0.1:8000
goto :eof

:error
echo.
echo Something went wrong. Make sure Python 3.10 or newer is installed and was
echo added to PATH during installation: https://www.python.org/downloads/
pause
exit /b 1
