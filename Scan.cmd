@echo off
cd /d "%~dp0"
python -X utf8 radar.py
if errorlevel 1 (
 echo Previous data retained. Check YOUTUBE_API_KEY or network.
 pause
 exit /b 1
)
start "" "%~dp0RobloxRadar.html"
