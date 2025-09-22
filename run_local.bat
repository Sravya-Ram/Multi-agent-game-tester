@echo off
start cmd /k "uvicorn backend.main:app --reload --port 8000"
timeout /t 2
streamlit run streamlit_app.py
