from __future__ import annotations

from typing import Dict

from app.models.schemas import CampaignPerformanceInput


def safe_divide(numerator: float, denominator: float) -> float:
    """Divide safely and return 0 when the denominator is zero."""

    if denominator == 0:
        return 0.0
    return numerator / denominator


def calculate_performance_metrics(data: CampaignPerformanceInput) -> Dict[str, float]:
    """Calculate core campaign metrics with zero-division protection."""

    ctr = safe_divide(data.clicks, data.impressions) * 100
    cpl = safe_divide(data.spend, data.leads)
    conversion_rate = safe_divide(data.leads, data.clicks) * 100
    cost_per_sale = safe_divide(data.spend, data.sales_or_admissions)

    return {
        "ctr": round(ctr, 2),
        "cpl": round(cpl, 2),
        "conversion_rate": round(conversion_rate, 2),
        "cost_per_sale_or_admission": round(cost_per_sale, 2),
    }
