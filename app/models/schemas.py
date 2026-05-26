from __future__ import annotations

from typing import Any, Dict, List

from pydantic import BaseModel, Field


class BusinessInput(BaseModel):
    """User-supplied business context for campaign generation."""

    business_name: str = Field(..., min_length=1)
    industry: str = Field(..., min_length=1)
    product_service: str = Field(..., min_length=1)
    target_customer: str = Field(..., min_length=1)
    city: str = Field(..., min_length=1)
    budget: str = Field(..., min_length=1)
    goal: str = Field(..., min_length=1)
    website_or_phone: str = Field(..., min_length=1)
    brand_tone: str = Field(..., min_length=1)
    offer_details: str = Field(..., min_length=1)
    customer_problem: str = Field(..., min_length=1)
    proof_or_credibility: str = Field(..., min_length=1)


class CampaignOutput(BaseModel):
    """Combined output produced by all marketing agents."""

    strategy: Dict[str, Any]
    creative: Dict[str, Any]
    funnel: Dict[str, Any]
    emails: Dict[str, Any]
    flow_json: Dict[str, Any]
    checklist: Dict[str, Any]


class LeadInput(BaseModel):
    """Lead record captured from the Streamlit CRM form."""

    lead_name: str = Field(..., min_length=1)
    phone: str = Field(..., min_length=1)
    email: str = Field(..., min_length=1)
    source: str = Field(..., min_length=1)
    interest_level: str = Field(..., min_length=1)
    notes: str = Field(default="")


class CampaignPerformanceInput(BaseModel):
    """Campaign performance metrics used for tracking and optimization."""

    campaign_name: str = Field(..., min_length=1)
    platform: str = Field(..., min_length=1)
    impressions: int = Field(..., ge=0)
    clicks: int = Field(..., ge=0)
    leads: int = Field(..., ge=0)
    spend: float = Field(..., ge=0)
    sales_or_admissions: int = Field(..., ge=0)


class OptimizationOutput(BaseModel):
    """Structured recommendations for improving campaign performance."""

    performance_summary: str
    problem_detected: str
    budget_recommendation: str
    creative_recommendation: str
    funnel_recommendation: str
    next_7_day_action_plan: List[str]
