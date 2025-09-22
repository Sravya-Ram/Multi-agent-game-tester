import random, datetime, json
from typing import List, Dict

class Planner:
    """Planner: uses LangChain if available to generate and score candidate test cases.
    Falls back to a simple internal generator when LangChain is not installed.
    Each candidate is a dict with id, name, description, score, and steps (list of steps).
    """
    def __init__(self):
        try:
            # optional: try to import LangChain components
            import langchain
            self.langchain_available = True
        except Exception:
            self.langchain_available = False

    def generate_candidates(self, target_url: str, n: int = 20) -> List[Dict]:
        if self.langchain_available:
            # A very lightweight use of LangChain would be placed here.
            # For the POC we fallback to deterministic generation.
            pass
        candidates = []
        for i in range(1, n+1):
            steps = self._generate_steps(i)
            candidates.append({
                "id": f"tc_{i}",
                "name": f"Number puzzle test {i}",
                "description": f"Auto-generated test {i} for {target_url}",
                "score": round(random.uniform(0.4, 0.99), 3),
                "steps": steps
            })
        # sort by score desc for stable selection
        candidates.sort(key=lambda x: x['score'], reverse=True)
        return candidates

    def select_top(self, candidates: List[Dict], k: int = 10) -> List[Dict]:
        return candidates[:k]

    def _generate_steps(self, seed:int):
        # Simple step sequences that may include probing moves for a number puzzle game.
        random.seed(seed)
        steps = []
        # generate 3-6 steps
        for s in range(random.randint(3,6)):
            op = random.choice(['click_cell', 'enter_value', 'press_submit', 'press_reset', 'hover_hint'])
            if op == 'click_cell':
                steps.append({"action": "click", "selector": f".cell-{random.randint(0,4)}-{random.randint(0,4)}"})
            elif op == 'enter_value':
                steps.append({"action": "input", "selector": f".cell-{random.randint(0,4)}-{random.randint(0,4)}", "value": random.randint(1,9)})
            else:
                steps.append({"action": "action", "name": op})
        return steps
