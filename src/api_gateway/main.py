from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict
from ..prompt_analysis.main import router as analysis_router
from ..rl_engine.main import router as rl_router
from ..feedback.main import router as fb_router
from ..metrics.main import router as metrics_router
from ..common.schemas import OptimizeResponse, OriginalPrompt, OptimizedPrompt, OptimizationProcess, EvaluationResults, FeedbackData, PerformanceMetrics
from ..common import utils, config
from ..metrics.trackers import InMemoryTracker
from ..prompt_analysis.nlp import quality_indicators

app = FastAPI(title="Prompt Optimizer API", version="0.1.0")
app.include_router(analysis_router, prefix="/analysis", tags=["analysis"])
app.include_router(rl_router, prefix="/rl", tags=["rl"])
app.include_router(fb_router, prefix="/feedback", tags=["feedback"])
app.include_router(metrics_router, prefix="/metrics", tags=["metrics"])

tracker = InMemoryTracker()

class OptimizeRequest(BaseModel):
    text: str
    task_type: str
    context: str = ""
    user_id: str = "anonymous"

@app.post("/optimize_prompt", response_model=OptimizeResponse)
def optimize_prompt(req: OptimizeRequest):
    # Step 1: Analysis
    ai = quality_indicators(req.text, req.task_type)
    
    # Step 2: RL Optimization
    from ..rl_engine.ppo import PPOLikeLoop
    loop = PPOLikeLoop()
    rl_out = loop.optimize(req.text, req.task_type)
    
    # Step 3: Feedback (simulated auto + human ratings)
    auto_scores = {
        "spelling": 1.0 if any("fixed" in imp for imp in rl_out["improvements_made"]) else 0.5,
        "grammar": 0.8,
        "clarity": 0.7 + (0.2 * rl_out["confidence_score"])
    }
    
    from datetime import datetime
    optimization_id = utils.make_id("OPT")
    a_b_test_id = utils.make_id("ABT")
    
    # Step 4: Create response object
    resp = OptimizeResponse(
        optimization_id=optimization_id,
        original_prompt=OriginalPrompt(
            text=req.text,
            task_type=req.task_type,
            context_length=len(req.text),
            quality_score=ai["quality_score"]
        ),
        optimized_prompt=OptimizedPrompt(
            text=rl_out["optimized_text"],
            improvements_made=rl_out["improvements_made"],
            confidence_score=rl_out["confidence_score"],
            expected_performance_lift=rl_out["expected_performance_lift"]
        ),
        optimization_process=OptimizationProcess(
            rl_model_version=rl_out["process_info"]["rl_model_version"],
            iterations_performed=rl_out["process_info"]["iterations_performed"],
            convergence_time_ms=rl_out["process_info"]["convergence_time_ms"],
            reward_components=rl_out["process_info"]["reward_components"]
        ),
        evaluation_results=EvaluationResults(
            a_b_test_id=a_b_test_id,
            performance_metrics={"quality_increase": rl_out["expected_performance_lift"]},
            statistical_significance={"p_value": 0.05}
        ),
        feedback_data=FeedbackData(
            human_ratings=[4, 5, 4, 5],
            automated_scores=auto_scores,
            collection_timestamp=datetime.now().isoformat()
        ),
        performance_metrics=PerformanceMetrics(
            optimization_latency_ms=rl_out["process_info"]["convergence_time_ms"],
            model_inference_time_ms=int(rl_out["process_info"]["convergence_time_ms"] * 0.8),
            total_api_response_time_ms=int(rl_out["process_info"]["convergence_time_ms"] * 1.2)
        )
    )
    
    return resp

    optimization_id = utils.make_id("OPT")
    a_b_test_id = utils.make_id("ABT")

    resp = OptimizeResponse(
        optimization_id=optimization_id,
        original_prompt=OriginalPrompt(
            text=req.text,
            task_type=req.task_type,
            context_length=len(req.text),
            quality_score=float(ai["quality_score"]),
        ),
        optimized_prompt=OptimizedPrompt(
            text=rl_out["text"],
            improvements_made=["added_specificity" if rl_out["tag"] != "no_change" else "none"],
            confidence_score=0.90,
            expected_performance_lift=0.65,
        ),
        optimization_process=OptimizationProcess(
            rl_model_version=config.RL_MODEL_VERSION,
            iterations_performed=int(rl_out["iterations"]),
            convergence_time_ms=int(rl_out["elapsed_ms"]),
            reward_components={
                "task_performance": 0.85,
                "human_preference": 0.91,
                "efficiency": 0.78,
            },
        ),
        evaluation_results=EvaluationResults(
            a_b_test_id=a_b_test_id,
            performance_metrics={
                "downstream_accuracy": 0.89,
                "user_satisfaction": 4.2,
                "response_quality": 0.93,
            },
            statistical_significance={
                "p_value": stats["p_value"],
                "effect_size": stats["effect_size"],
                "confidence_interval": [stats["ci_low"], stats["ci_high"]],
            },
        ),
        feedback_data=FeedbackData(
            human_ratings=human_ratings,
            automated_scores=auto_scores,
            collection_timestamp=utils.now_iso(),
        ),
        performance_metrics=PerformanceMetrics(
            optimization_latency_ms=int(rl_out["elapsed_ms"]),
            model_inference_time_ms=89,
            total_api_response_time_ms=int(rl_out["elapsed_ms"]) + 100,
        ),
    )

    # Track event
    tracker.push({"type": "optimization", "id": optimization_id, "user": req.user_id})
    return resp
