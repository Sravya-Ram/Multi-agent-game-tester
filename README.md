# Multi-Agent Game Tester — POC
Target game: https://play.ezygamers.com/

## Overview
This repository is a proof-of-concept multi-agent game tester for a web number/math puzzle game.
It includes:
- Backend: FastAPI app that plans test cases (using LangChain if available), selects and executes tests,
  captures artifacts, validates with repeat and cross-agent checks, and produces a report.
- Frontend: Streamlit app to trigger planning & execution and view generated reports.
- Executor supports Playwright-based real browser automation if installed; otherwise falls back to a simulator/mock mode.

## What you get in this ZIP
- `backend/` — FastAPI app and modules (planner, executor, reporting)
- `streamlit_app.py` — simple Streamlit UI to call the backend
- `requirements.txt` — packages to install
- `run_local.sh` — convenience script to run backend + frontend (Linux/macOS)
- `run_local.bat` — convenience script for Windows
- `demo_instructions.txt` — short steps to record a demo video
- `example_report.json` — sample report output

## Quick start (recommended)
1. Create a Python virtual environment (python 3.10+ recommended):
   - Windows:
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\activate
     ```
   - macOS / Linux:
     ```bash
     python -m venv .venv
     source .venv/bin/activate
     ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   Optional: to enable real browser testing, install Playwright and run:
   ```bash
   playwright install
   ```
3. Start the backend FastAPI server:
   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```
4. In another terminal, start the Streamlit UI:
   ```bash
   streamlit run streamlit_app.py
   ```
5. Use the Streamlit UI to plan tests, run execution, and view/download reports.

## Notes
- This POC is intentionally self-contained. If LangChain or Playwright are not installed, the system will gracefully fallback to local planner and simulator executor respectively.
- The `backend/executor.py` contains a simulated runner that records artifacts (screenshots/emulated HTML) if Playwright is not available.

## Deliverables for evaluation
- Provide a GitHub repository link (you can upload this project folder as a repo).
- Record a short demo video (30–90 seconds) showing:
  - Starting backend and Streamlit UI
  - Clicking "Generate Plan" to create candidate tests
  - Running execution and opening the produced report (show sample artifacts)

Enjoy — open issues if you want features added!
