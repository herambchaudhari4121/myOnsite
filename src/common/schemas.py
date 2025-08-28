from pydantic import BaseModel, Field
from typing import List, Dict, Any, Tuple

class OriginalPrompt(BaseModel):
    text: str
    task_type: str
    context_length: int
    quality_score: float

class OptimizedPrompt(BaseModel):
    text: str
    improvements_made: List[str]
    confidence_score: float
    expected_performance_lift: float

class OptimizationProcess(BaseModel):
    rl_model_version: str
    iterations_performed: int
    convergence_time_ms: int
    reward_components: Dict[str, float]

class EvaluationResults(BaseModel):
    a_b_test_id: str
    performance_metrics: Dict[str, float]
    statistical_significance: Dict[str, Any]

class FeedbackData(BaseModel):
    human_ratings: List[int]
    automated_scores: Dict[str, float]
    collection_timestamp: str

class PerformanceMetrics(BaseModel):
    optimization_latency_ms: int
    model_inference_time_ms: int
    total_api_response_time_ms: int

class OptimizeResponse(BaseModel):
    optimization_id: str
    original_prompt: OriginalPrompt
    optimized_prompt: OptimizedPrompt
    optimization_process: OptimizationProcess
    evaluation_results: EvaluationResults
    feedback_data: FeedbackData
    performance_metrics: PerformanceMetrics
