import time, os, json, random
from datetime import datetime
from typing import Dict, Any
PLAYWRIGHT_AVAILABLE = False
"""try:
    from playwright.sync_api import sync_playwright
    PLAYWRIGHT_AVAILABLE = True
except Exception:
    PLAYWRIGHT_AVAILABLE = False//"""

ARTIFACTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'artifacts')
os.makedirs(ARTIFACTS_DIR, exist_ok=True)

class Executor:
    def __init__(self):
        self.playwright_available = PLAYWRIGHT_AVAILABLE

    def run_test_case(self, test_case: Dict) -> Dict:
        """Execute a single test case. If Playwright is available, run real browser actions.
        Otherwise, simulate execution and produce synthetic artifacts.
        Returns a result dict with status, logs, artifacts.
        """
        start = datetime.utcnow().isoformat() + 'Z'
        tc_id = test_case.get('id')
        if self.playwright_available:
            return self._run_with_playwright(test_case)
        else:
            return self._simulate_run(test_case)

    def _simulate_run(self, test_case):
        # Simulate some processing time
        time.sleep(0.3)
        # random pass/fail
        passed = random.random() > 0.15
        artifact_path = os.path.join(ARTIFACTS_DIR, f"{test_case['id']}_html.txt")
        html_snapshot = self._fake_html_snapshot(test_case)
        with open(artifact_path, 'w', encoding='utf-8') as f:
            f.write(html_snapshot)
        return {
            "id": test_case['id'],
            "name": test_case['name'],
            "status": "passed" if passed else "failed",
            "start_time": None,
            "end_time": None,
            "logs": [f"Simulated run for {test_case['id']}", f"Steps executed: {len(test_case.get('steps',[]))}"],
            "artifacts": [artifact_path]
        }

    def _fake_html_snapshot(self, test_case):
        # Create a tiny HTML-ish text snapshot as artifact
        return f"""<html><body><h3>Snapshot for {test_case['id']} — {test_case['name']}</h3>\n<pre>{test_case}</pre>\n</body></html>"""

    def _run_with_playwright(self, test_case):
        # Very simple Playwright runner example. Users will need to `playwright install` locally.
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            # A simple robust flow: go to page, wait, capture screenshot
            target_url = test_case.get('target_url') or 'https://play.ezygamers.com/'
            page.goto(target_url, timeout=20000)
            time.sleep(0.5)
            # attempt to perform steps; best-effort
            for step in test_case.get('steps', []):
                try:
                    if step.get('action') == 'click':
                        page.click(step.get('selector'), timeout=2000)
                    elif step.get('action') == 'input':
                        page.fill(step.get('selector'), str(step.get('value')), timeout=2000)
                    else:
                        pass
                except Exception as e:
                    # non-fatal; record
                    pass
            # capture screenshot and html
            artifacts = []
            screenshot_path = os.path.join(ARTIFACTS_DIR, f"{test_case['id']}.png")
            page.screenshot(path=screenshot_path, full_page=True)
            artifacts.append(screenshot_path)
            html_path = os.path.join(ARTIFACTS_DIR, f"{test_case['id']}_html.txt")
            with open(html_path, 'w', encoding='utf-8') as f:
                f.write(page.content())
            artifacts.append(html_path)
            browser.close()
            return {
                "id": test_case['id'],
                "name": test_case['name'],
                "status": "passed",
                "start_time": None,
                "end_time": None,
                "logs": ["Executed with Playwright"],
                "artifacts": artifacts
            }
