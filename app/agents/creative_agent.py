from __future__ import annotations

from app.models.schemas import BusinessInput
from app.services.llm_service import LLMService
from app.utils.prompts import build_creative_prompt


class CreativeAgent:
    """Creates hooks, captions, and ad copy."""

    def __init__(self, llm_service: LLMService | None = None) -> None:
        self.llm_service = llm_service or LLMService()

    def run(self, business_input: BusinessInput) -> dict:
        prompt = build_creative_prompt(business_input)
        return self.llm_service.generate_json(prompt)
