@echo off
cd /d "%~dp0"
.venv\Scripts\python.exe -m pytest -m real_order --alluredir=allure-results --allure-no-capture
pause
