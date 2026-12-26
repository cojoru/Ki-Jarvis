@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist jarvis_key.txt (echo Erst SETUP_JARVIS.bat starten.&pause&exit /b 1)
set /p OPENAI_API_KEY=<jarvis_key.txt
py windows_agent\server.py
pause
