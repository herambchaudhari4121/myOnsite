from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict, Tuple
from .rlhf import bradley_terry

router = APIRouter()

class Feedback(BaseModel):
    ratings: List[int] = [4,5,4,5]  # demo
    pairs: List[List[int]] = [[0,1],[2,1]]

@router.post("/submit_feedback")
def submit_feedback(fb: Feedback):
    strengths = bradley_terry([tuple(p) for p in fb.pairs], n_items=3)
    auto_scores = {"clarity": 0.91, "completeness": 0.87, "specificity": 0.94}
    return {"human_ratings": fb.ratings, "automated_scores": auto_scores, "preference": strengths}
