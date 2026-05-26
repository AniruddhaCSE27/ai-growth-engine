from __future__ import annotations

from app.models.schemas import CampaignPerformanceInput
from app.services.llm_service import LLMService
from app.utils.metrics import calculate_performance_metrics
from app.utils.prompts import build_optimization_prompt


class OptimizationAgent:
    """Analyzes campaign performance and recommends improvements."""

    def __init__(self, llm_service: LLMService | None = None) -> None:
        self.llm_service = llm_service or LLMService()

    def run(self, performance_input: CampaignPerformanceInput) -> dict:
        metrics = calculate_performance_metrics(performance_input)
        prompt = build_optimization_prompt(performance_input, metrics)
        return self.llm_service.generate_json(prompt)
