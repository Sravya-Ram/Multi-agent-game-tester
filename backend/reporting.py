import json, os, datetime
REPORTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'reports')
os.makedirs(REPORTS_DIR, exist_ok=True)

class Reporter:
    def __init__(self):
        self._latest = None

    def build_report(self, target_url, all_candidates, selected, results):
        now = datetime.datetime.utcnow().isoformat() + 'Z'
        passed = sum(1 for r in results if r.get('status')=='passed')
        failed = len(results) - passed
        summary = {
            "generated": now,
            "target_url": target_url,
            "total_candidates": len(all_candidates),
            "executed": len(results),
            "passed": passed,
            "failed": failed
        }
        report = {
            "summary": summary,
            "candidates": all_candidates,
            "selected": selected,
            "results": results
        }
        return report

    def save_report(self, report):
        ts = report['summary']['generated'].replace(':','').replace('-','').replace('Z','')
        fname = os.path.join(REPORTS_DIR, f"report_{ts}.json")
        with open(fname, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2)
        self._latest = fname
        return fname

    def latest_report_path(self):
        return self._latest
