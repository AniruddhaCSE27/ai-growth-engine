from __future__ import annotations

import json

from app.models.schemas import BusinessInput, CampaignPerformanceInput


def business_summary(data: BusinessInput) -> str:
    """Render business details into a clean JSON string for prompts."""

    return json.dumps(data.model_dump(), indent=2)


def build_strategy_prompt(data: BusinessInput) -> str:
    return f"""
Create a focused marketing strategy for the following business.

Business details:
{business_summary(data)}

Return JSON with exactly these keys:
- campaign_goal
- positioning
- offer_angle
- target_audience
- audience_personas
- customer_pain_points
- objections
- funnel_recommendation

Requirements:
- Make it practical for freelancers, agencies, founders, and small businesses.
- Keep the tone aligned to the brand_tone field.
- audience_personas should contain 2 to 3 clear personas.
- objections should be a list.
- funnel_recommendation should explain why the funnel fits the budget and goal.
""".strip()


def build_creative_prompt(data: BusinessInput) -> str:
    return f"""
Create ad creatives for the following business.

Business details:
{business_summary(data)}

Return JSON with exactly these keys:
- campaign_objective
- audience_targeting
- budget_split
- ad_sets
- hooks
- instagram_captions
- meta_ads
- emotional_angles
- testing_plan

Requirements:
- campaign_objective should match the business goal.
- audience_targeting should include demographics, interests, and location suggestions.
- budget_split should explain how to divide budget between testing, retargeting, and scaling.
- ad_sets must contain exactly 3 ad sets.
- Each ad set must include ad_set_name, audience, budget, and creatives.
- Each ad set creatives list must contain exactly 3 creative ideas.
- hooks must contain 10 distinct ad hooks.
- instagram_captions must contain 5 captions.
- meta_ads must contain 3 items.
- Each meta_ads item must include headline, primary_text, description, and CTA.
- emotional_angles must contain 3 short emotional directions.
- testing_plan should be a concise list for what to test first.
- Make outputs platform-ready and conversion-focused.
""".strip()


def build_funnel_prompt(data: BusinessInput) -> str:
    return f"""
Design a simple marketing funnel for this business.

Business details:
{business_summary(data)}

Return JSON with exactly these keys:
- awareness_stage
- consideration_stage
- conversion_stage
- landing_page_sections
- CTA_recommendations
- lead_magnet_ideas

Requirements:
- Keep it realistic for the provided city, target customer, budget, and goal.
- landing_page_sections should be an ordered list of sections.
- CTA_recommendations should be a list.
- lead_magnet_ideas should include 3 ideas.
""".strip()


def build_email_prompt(data: BusinessInput) -> str:
    return f"""
Write a five-email follow-up sequence for this business.

Business details:
{business_summary(data)}

Return JSON with exactly these keys:
- five_email_sequence

Requirements:
- Provide exactly 5 emails.
- Each email must include email_number, subject_line, body, and CTA.
- Sequence should move from trust-building to conversion.
- Make the writing easy to send with minimal editing.
""".strip()


def build_flow_json_prompt(data: BusinessInput) -> str:
    return f"""
Create a Google Flow-ready creative JSON concept for a premium black theme 4:5 lead generation ad.

Business details:
{business_summary(data)}

Return JSON with exactly these keys:
- canvas
- background
- headline
- subheadline
- benefits_section
- person_visual
- features_strip
- CTA_section
- brand_footer
- design_rules

Requirements:
- canvas must include aspect_ratio set to 4:5 and resolution set to 1080x1350.
- The visual style should feel premium, modern, and conversion-focused.
- person_visual should describe either a person visual or product visual if that suits the business better.
- design_rules should be a list of practical creative instructions.
- CTA_section must make sense for the campaign goal.
""".strip()


def build_checklist_prompt(data: BusinessInput) -> str:
    return f"""
Create a campaign launch checklist for this business.

Business details:
{business_summary(data)}

Return JSON with exactly these keys:
- pre_launch
- launch_day
- post_launch_optimization

Requirements:
- Each section should be a concise list of actionable checklist items.
- Keep the checklist useful for a beginner launching a real campaign.
""".strip()


def build_optimization_prompt(
    data: CampaignPerformanceInput, metrics: dict[str, float]
) -> str:
    return f"""
Review the following campaign performance and recommend optimizations.

Campaign performance:
{json.dumps(data.model_dump(), indent=2)}

Calculated metrics:
{json.dumps(metrics, indent=2)}

Return JSON with exactly these keys:
- performance_summary
- problem_detected
- budget_recommendation
- creative_recommendation
- funnel_recommendation
- next_7_day_action_plan

Requirements:
- Identify the weakest area based on CTR, CPL, conversion rate, and cost per sale or admission.
- budget_recommendation should explain whether to scale, hold, or reduce spend.
- creative_recommendation should focus on hooks, messaging, targeting, or visual direction.
- funnel_recommendation should improve landing page, lead quality, follow-up, or conversion flow.
- next_7_day_action_plan must contain 5 to 7 practical action items.
- Keep the advice beginner-friendly and specific.
""".strip()
