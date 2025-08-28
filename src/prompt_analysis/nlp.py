import re
from typing import Dict

LANG_HINTS = ["python", "java", "c++", "sql", "javascript", "typescript"]

def quality_indicators(text: str, task_type: str) -> Dict[str, float]:
    t = text.lower()
    clarity = 1.0 - min(len(t)/500, 1.0) * 0.2  # very rough
    specificity = 0.2 + 0.8*any(lang in t for lang in LANG_HINTS)
    constraints = 0.1 + 0.2*len(re.findall(r"must|include|avoid|explain|time complexity|type hints", t))
    completeness = min(1.0, 0.3 + 0.1*len(re.findall(r"example|input|output|steps|explain", t)))
    score = min(1.0, 0.25*clarity + 0.35*specificity + 0.2*constraints + 0.2*completeness)
    return {
        "clarity": float(clarity),
        "specificity": float(specificity),
        "constraints": float(constraints),
        "completeness": float(completeness),
        "quality_score": float(score),
    }
