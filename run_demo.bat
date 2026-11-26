@echo off
cd /d "%~dp0"

if exist allure-demo-results rmdir /s /q allure-demo-results

.venv\Scripts\python.exe -m pytest -m demo --alluredir=allure-demo-results --allure-no-capture

pause
