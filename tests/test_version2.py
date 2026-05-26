from pathlib import Path

from app.agents.optimization_agent import OptimizationAgent
from app.models.schemas import CampaignPerformanceInput
from app.services import csv_service
from app.utils.metrics import calculate_performance_metrics


class FakeLLMService:
    def generate_json(self, prompt: str) -> dict:
        return {
            "performance_summary": "CTR is below target and CPL is rising.",
            "problem_detected": "Low click-through rate is reducing lead volume.",
            "budget_recommendation": "Hold budget steady until a stronger creative wins.",
            "creative_recommendation": "Test sharper hooks and clearer offer-led headlines.",
            "funnel_recommendation": "Tighten the landing page CTA and reduce form friction.",
            "next_7_day_action_plan": [
                "Launch two new hook tests.",
                "Refresh the lead form headline.",
                "Pause the weakest audience.",
                "Shift more spend to the better CTR ad set.",
                "Review lead quality after three days.",
            ],
        }


def test_save_lead_to_csv(tmp_path: Path) -> None:
    leads_file = tmp_path / "leads.csv"

    csv_service.append_row(
        leads_file,
        csv_service.LEAD_HEADERS,
        {
            "lead_name": "Asha Kapoor",
            "phone": "9999999999",
            "email": "asha@example.com",
            "source": "Instagram",
            "interest_level": "Hot",
            "notes": "Asked for a callback tomorrow",
        },
    )

    rows = csv_service.read_rows(leads_file, csv_service.LEAD_HEADERS)

    assert len(rows) == 1
    assert rows[0]["lead_name"] == "Asha Kapoor"
    assert rows[0]["interest_level"] == "Hot"


def test_metric_calculation_handles_zero_division() -> None:
    data = CampaignPerformanceInput(
        campaign_name="Zero Test",
        platform="Meta Ads",
        impressions=0,
        clicks=0,
        leads=0,
        spend=2500.0,
        sales_or_admissions=0,
    )

    metrics = calculate_performance_metrics(data)

    assert metrics["ctr"] == 0.0
    assert metrics["cpl"] == 0.0
    assert metrics["conversion_rate"] == 0.0
    assert metrics["cost_per_sale_or_admission"] == 0.0


def test_optimization_agent_returns_expected_structure() -> None:
    data = CampaignPerformanceInput(
        campaign_name="Spring Leads",
        platform="Meta Ads",
        impressions=15000,
        clicks=210,
        leads=12,
        spend=8500.0,
        sales_or_admissions=3,
    )

    agent = OptimizationAgent(llm_service=FakeLLMService())
    result = agent.run(data)

    expected_keys = {
        "performance_summary",
        "problem_detected",
        "budget_recommendation",
        "creative_recommendation",
        "funnel_recommendation",
        "next_7_day_action_plan",
    }

    assert set(result.keys()) == expected_keys
    assert isinstance(result["next_7_day_action_plan"], list)
