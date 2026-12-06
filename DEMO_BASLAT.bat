@echo off
chcp 65001 >nul
cd /d "%~dp0"
py -3 otomasyon.py --mode demo --open
if errorlevel 1 echo Python 3 veya uygulama hatasi. README dosyasini kontrol edin.
pause
