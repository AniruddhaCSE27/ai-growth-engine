from __future__ import annotations

import json
import os
from typing import Any, Dict

from dotenv import load_dotenv
from openai import OpenAI


class LLMService:
    """Small wrapper around the OpenAI SDK for JSON generation."""

    def __init__(self) -> None:
        load_dotenv()
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

        if not self.api_key:
            raise ValueError(
                "OPENAI_API_KEY is missing. Add it to your .env file before generating campaigns."
            )

        self.client = OpenAI(api_key=self.api_key)

    def generate_json(self, prompt: str) -> Dict[str, Any]:
        """Generate a JSON response from the configured OpenAI model."""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                temperature=0.7,
                response_format={"type": "json_object"},
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a senior marketing strategist. "
                            "Always return valid JSON only, with no markdown."
                        ),
                    },
                    {"role": "user", "content": prompt},
                ],
            )
            content = response.choices[0].message.content
            if not content:
                raise ValueError("The OpenAI API returned an empty response.")

            return json.loads(content)
        except json.JSONDecodeError as exc:
            raise ValueError(
                "The AI response could not be parsed as JSON. Please try again."
            ) from exc
        except Exception as exc:  # pragma: no cover - network and SDK errors
            raise RuntimeError(f"OpenAI request failed: {exc}") from exc
