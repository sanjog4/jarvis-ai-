@echo off
echo Starting A.D.A Backend...
call venv\Scripts\activate
set "PATH=C:\Windows\System32;C:\Windows;C:\Windows\System32\Wbem;%PATH%"
python backend/server.py
pause
