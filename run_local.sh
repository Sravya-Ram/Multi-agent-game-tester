#!/usr/bin/env bash
# Start backend (port 8000) and Streamlit UI (port 8501) in background
uvicorn backend.main:app --reload --port 8000 &
sleep 1
streamlit run streamlit_app.py
