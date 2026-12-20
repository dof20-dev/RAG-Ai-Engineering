@echo off
chcp 65001 >nul
cd /d "C:\Users\admin\Desktop\RAG-Ai-Engineering"
call .venv\Scripts\activate.bat
python ask.py %*
pause