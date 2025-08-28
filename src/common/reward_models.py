from typing import Dict

def compose_reward(components: Dict[str, float]) -> float:
    # naive weighted sum for MVP; tune weights later
    w = {"task_performance": 0.5, "human_preference": 0.3, "efficiency": 0.2}
    return sum(w[k]*components.get(k, 0.0) for k in w)
