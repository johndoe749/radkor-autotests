@echo off
cd /d "%~dp0"
.venv\Scripts\python.exe -m pytest --alluredir=allure-results --clean-alluredir --allure-no-capture
pause
