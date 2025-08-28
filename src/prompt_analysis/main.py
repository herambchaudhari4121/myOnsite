from fastapi import APIRouter
from pydantic import BaseModel
from .nlp import quality_indicators

router = APIRouter()

class AnalyzeRequest(BaseModel):
    text: str
    task_type: str

@router.post("/analyze")
def analyze(req: AnalyzeRequest):
    qi = quality_indicators(req.text, req.task_type)
    return {"context_length": len(req.text), **qi}
