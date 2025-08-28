from typing import List, Dict
import random, math

def bootstrap_pvalue(metric_a: List[float], metric_b: List[float], n_boot: int = 2000) -> Dict[str, float]:
    import numpy as np
    a, b = np.array(metric_a), np.array(metric_b)
    obs = b.mean() - a.mean()
    diffs = []
    for _ in range(n_boot):
        sa = np.random.choice(a, size=a.size, replace=True)
        sb = np.random.choice(b, size=b.size, replace=True)
        diffs.append(sb.mean() - sa.mean())
    diffs = np.array(diffs)
    p = float((np.abs(diffs) >= abs(obs)).mean())
    # rough CI
    lo, hi = float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))
    return {"p_value": p, "effect_size": obs, "ci_low": lo, "ci_high": hi}
