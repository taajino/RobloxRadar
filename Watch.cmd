@echo off
cd /d "%~dp0"
if not defined YOUTUBE_API_KEY (
 echo Missing YOUTUBE_API_KEY
 pause
 exit /b 1
)
echo Roblox Radar - hourly scans. Close this window to stop. Refresh HTML after each scan.
:loop
python -X utf8 radar.py
if errorlevel 1 echo Scan failed. Retrying next hour.
timeout /t 3600 /nobreak >nul
if errorlevel 1 exit /b 1
goto loop
