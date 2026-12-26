@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (echo Bitte Python 3.11+ installieren: https://www.python.org/downloads/windows/ & echo Add python.exe to PATH aktivieren & pause & exit /b 1)
if not exist "jarvis_key.txt" (
 echo API-Schluessel erstellen: https://platform.openai.com/api-keys
 echo API-Nutzung wird separat von ChatGPT abgerechnet.
 set /p KEY=OpenAI API-Key einfuegen: 
 if "%KEY%"=="" (echo Kein Key eingegeben.&pause&exit /b 1)
 >jarvis_key.txt echo %KEY%
 attrib +h jarvis_key.txt
)
call START_JARVIS.bat
