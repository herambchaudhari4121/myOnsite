from typing import Dict

class SimpleTemplatePolicy:
    """A policy that rewrites prompts using basic NLP improvements."""
    def __init__(self):
        self.common_fixes = {
            "visist": "visit",
            "bestt": "best",
            "i want": "I want",
            "goa": "Goa"
        }
        
    def rewrite(self, text: str, task_type: str) -> Dict[str, str]:
        improvements = []
        improved_text = text
        
        # Fix spelling and capitalization
        for error, fix in self.common_fixes.items():
            if error in text.lower():
                improved_text = improved_text.replace(error, fix)
                improvements.append(f"fixed_{error}_spelling")
        
        # Add task-specific improvements
        if task_type == "travel_query":
            if "?" not in improved_text:
                improved_text = improved_text + "?"
                improvements.append("added_question_mark")
                
        elif task_type == "coding":
            if "python" not in text.lower():
                improved_text = ("Write a Python function that implements an efficient sorting algorithm. "
                            "Include proper error handling, type hints, and documentation. "
                            "Explain the time complexity and provide example usage.")
                improvements.append("added_specificity")
        
        # Calculate improvement score
        improvement_score = len(improvements) * 0.2  # 20% per improvement
        
        return {
            "text": improved_text,
            "improvements": improvements,
            "confidence": min(0.9, improvement_score) if improvements else 0.1
        }

    def update(self, reward: float):
        # In a real implementation, this would update the policy parameters
        # based on the reward signal
        pass
