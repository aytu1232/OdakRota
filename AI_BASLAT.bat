@echo off
chcp 65001 >nul
cd /d "%~dp0"
py -3 otomasyon.py --mode ollama --model qwen2.5:7b --open
pause
