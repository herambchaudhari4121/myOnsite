from fastapi import APIRouter
from pydantic import BaseModel
from .ppo import PPOLikeLoop

router = APIRouter()
loop = PPOLikeLoop()

class OptimizeRequest(BaseModel):
    text: str
    task_type: str

@router.post("/optimize")
def optimize(req: OptimizeRequest):
    res = loop.optimize(req.text, req.task_type)
    return res
