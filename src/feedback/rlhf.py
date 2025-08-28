from typing import List, Tuple
import math

def bradley_terry(pairs: List[Tuple[int, int]], n_items: int, iters: int = 50) -> List[float]:
    """Estimate item strengths from pairwise (winner, loser) pairs."""
    import numpy as np
    s = np.ones(n_items)  # strengths
    for _ in range(iters):
        grad = np.zeros(n_items)
        for w, l in pairs:
            pw = s[w] / (s[w] + s[l])
            grad[w] += (1 - pw)
            grad[l] -= (1 - pw)
        s += 0.1 * grad
        s = np.clip(s, 1e-3, None)
    return (s / s.sum()).tolist()
