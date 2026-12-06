@echo off
cd /d "%~dp0"
py -3 otomasyon.py --mode ollama --model qwen2.5:7b
if errorlevel 1 goto end
py -3 medya_v2.py --tts edge --open
:end
pause
