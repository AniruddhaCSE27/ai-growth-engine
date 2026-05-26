from fastapi.testclient import TestClient

from app.main import app
from app.models.schemas import BusinessInput
from app.utils.prompts import build_strategy_prompt

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "project": "AI Growth Engine"}


def test_strategy_prompt_contains_business_context() -> None:
    sample = BusinessInput(
        business_name="Nova Fitness",
        industry="Fitness",
        product_service="Personal training membership",
        target_customer="Busy professionals",
        city="Bengaluru",
        budget="₹40,000",
        goal="leads",
        website_or_phone="https://novafitness.example",
        brand_tone="bold",
        offer_details="14-day transformation challenge",
        customer_problem="They struggle to stay consistent with workouts",
        proof_or_credibility="150+ client transformations",
    )

    prompt = build_strategy_prompt(sample)

    assert "Nova Fitness" in prompt
    assert "14-day transformation challenge" in prompt
    assert "funnel_recommendation" in prompt
