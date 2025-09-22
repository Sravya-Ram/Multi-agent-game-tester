from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .planner import Planner
from .executor import Executor
from .reporting import Reporter
import asyncio

app = FastAPI(title="Multi-Agent Game Tester POC")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

planner = Planner()
executor = Executor()
reporter = Reporter()

@app.post('/plan')
async def create_plan(target_url: str):
    candidates = planner.generate_candidates(target_url=target_url, n=20)
    return {"candidates": candidates}

@app.post('/execute')
async def execute_plan(target_url: str, top_k: int = 10):
    # Select top_k (simple selection by planner score)
    candidates = planner.generate_candidates(target_url=target_url, n=20)
    selected = planner.select_top(candidates, k=top_k)
    results = []
    # run in sequence for simplicity; executor supports parallel extension
    for c in selected:
        res = executor.run_test_case(c)
        results.append(res)
    report = reporter.build_report(target_url, candidates, selected, results)
    reporter.save_report(report)
    return {"report_summary": report["summary"], "report_path": reporter.latest_report_path()}

@app.get('/report')
async def get_report():
    path = reporter.latest_report_path()
    if not path:
        return {"error": "no report generated yet"}
    with open(path, 'r') as f:
        return f.read()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
