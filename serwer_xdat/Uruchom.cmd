@echo off
setlocal
python -X utf8 "%~dp0serwer.py" %*
if errorlevel 1 pause
