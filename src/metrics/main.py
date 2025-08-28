from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
from .ab_test import bootstrap_pvalue
from .trackers import InMemoryTracker

router = APIRouter()
tracker = InMemoryTracker()

class ABRequest(BaseModel):
    a: List[float]
    b: List[float]

@router.post("/ab")
def ab(req: ABRequest):
    return bootstrap_pvalue(req.a, req.b)

@router.get("/events")
def events():
    return tracker.get_recent()
