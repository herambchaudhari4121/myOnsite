import re, time, hashlib, json
from typing import Dict

def now_iso():
    import datetime as dt
    return dt.datetime.utcnow().replace(microsecond=0).isoformat() + "Z"

def redact(text: str) -> str:
    return re.sub(r"\b(\d{12,16})\b", "[REDACTED]", text)

def make_id(prefix: str) -> str:
    # simple deterministic-ish id for demo
    h = hashlib.md5((prefix + str(time.time())).encode()).hexdigest()[:8]
    return f"{prefix}-{h}"

def safe_float(x, default=0.0):
    try:
        return float(x)
    except Exception:
        return default
