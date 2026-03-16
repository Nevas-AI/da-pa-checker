@echo off
REM ============================================================
REM  Setup Windows Task Scheduler for DA/PA Checker
REM  Reads SCHEDULE_TIME from .env file.
REM  Run this script as Administrator to register the task.
REM ============================================================

echo.
echo  ============================================
echo   DA/PA Checker - Task Scheduler Setup
echo  ============================================
echo.

SET PYTHON_EXE=C:\Python313\python.exe
SET SCRIPT_PATH=c:\Users\Nevas\.gemini\antigravity\scratch\da-pa-checker\run_and_email.py
SET WORKING_DIR=c:\Users\Nevas\.gemini\antigravity\scratch\da-pa-checker
SET TASK_NAME=DA_PA_Checker_Daily
SET ENV_FILE=%WORKING_DIR%\.env

REM Read SCHEDULE_TIME from .env (default: 08:00)
SET SCHEDULE_TIME=08:00
FOR /F "tokens=1,2 delims==" %%A IN ('findstr /B "SCHEDULE_TIME" "%ENV_FILE%" 2^>nul') DO (
    SET SCHEDULE_TIME=%%B
)
REM Trim any spaces
SET SCHEDULE_TIME=%SCHEDULE_TIME: =%

echo  Python:      %PYTHON_EXE%
echo  Script:      %SCRIPT_PATH%
echo  Working Dir: %WORKING_DIR%
echo  Task Name:   %TASK_NAME%
echo  Schedule:    Daily at %SCHEDULE_TIME%
echo.

REM Delete existing task if it exists (ignore errors)
schtasks /delete /tn "%TASK_NAME%" /f >nul 2>&1

REM Create the scheduled task
schtasks /create ^
    /tn "%TASK_NAME%" ^
    /tr "\"%PYTHON_EXE%\" \"%SCRIPT_PATH%\"" ^
    /sc daily ^
    /st %SCHEDULE_TIME% ^
    /rl HIGHEST ^
    /f

if %errorlevel% equ 0 (
    echo.
    echo  [OK] Task "%TASK_NAME%" created successfully!
    echo  [OK] It will run daily at %SCHEDULE_TIME%.
    echo.
    echo  To change time: edit SCHEDULE_TIME in .env, then re-run this script.
    echo.
    echo  To verify:  schtasks /query /tn "%TASK_NAME%"
    echo  To delete:  schtasks /delete /tn "%TASK_NAME%" /f
    echo  To run now: schtasks /run /tn "%TASK_NAME%"
) else (
    echo.
    echo  [!] Failed to create task. Make sure to run as Administrator.
)

echo.
pause
