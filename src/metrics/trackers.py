import time, json
from typing import Dict, Any, List

class InMemoryTracker:
    def __init__(self):
        self.events: List[Dict[str, Any]] = []

    def push(self, event: Dict[str, Any]):
        event = {**event, "ts": time.time()}
        self.events.append(event)

    def get_recent(self, n: int = 50):
        return self.events[-n:]
