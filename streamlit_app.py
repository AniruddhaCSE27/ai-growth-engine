from __future__ import annotations

import json
from typing import Any, Dict, List

import requests
import streamlit as st

from app.main import generate_campaign_package, generate_optimization_package
from app.models.schemas import BusinessInput, CampaignPerformanceInput, LeadInput
from app.services.csv_service import (
    get_leads,
    get_performance_rows,
    initialize_data_files,
    save_lead,
    save_performance,
)
from app.utils.metrics import calculate_performance_metrics

CAMPAIGN_API_URL = "http://127.0.0.1:8000/generate-campaign"
OPTIMIZE_API_URL = "http://127.0.0.1:8000/optimize-campaign"


def build_business_input(form_data: Dict[str, Any]) -> BusinessInput:
    return BusinessInput(**form_data)


def build_performance_input(form_data: Dict[str, Any]) -> CampaignPerformanceInput:
    return CampaignPerformanceInput(**form_data)


def build_lead_input(form_data: Dict[str, Any]) -> LeadInput:
    return LeadInput(**form_data)


def post_json(url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    response = requests.post(url, json=payload, timeout=120)
    response.raise_for_status()
    return response.json()


def generate_campaign_locally(payload: Dict[str, Any]) -> Dict[str, Any]:
    campaign = generate_campaign_package(build_business_input(payload))
    return campaign.model_dump()


def optimize_campaign_locally(payload: Dict[str, Any]) -> Dict[str, Any]:
    result = generate_optimization_package(build_performance_input(payload))
    return result.model_dump()


def render_json_block(data: Any) -> None:
    st.code(json.dumps(data, indent=2), language="json")


def render_key_metric(label: str, value: float, suffix: str = "") -> None:
    st.metric(label, f"{value:.2f}{suffix}")


def render_campaign_sections(result: Dict[str, Any]) -> None:
    st.subheader("Strategy")
    render_json_block(result["strategy"])

    st.subheader("Creatives")
    render_json_block(result["creative"])

    st.subheader("Funnel")
    render_json_block(result["funnel"])

    st.subheader("Emails")
    render_json_block(result["emails"])

    st.subheader("Checklist")
    render_json_block(result["checklist"])


def app() -> None:
    initialize_data_files()

    st.set_page_config(page_title="AI Growth Engine", layout="wide")

    st.title("AI Growth Engine")
    st.caption(
        "Version 2: campaign generation, lead capture, performance tracking, and optimization in one premium marketing workspace."
    )

    with st.sidebar:
        st.header("AI Marketing System")
        st.write(
            "Use Campaign Generator to create launch assets, Lead CRM to capture inquiries, Performance Tracker to log campaign numbers, and Optimization Agent to turn metrics into the next 7-day action plan."
        )
        st.write(
            "The app tries the FastAPI backend first for AI routes and falls back to direct local generation when the API is not running."
        )

    tabs = st.tabs(
        [
            "Campaign Generator",
            "Lead CRM",
            "Performance Tracker",
            "Optimization Agent",
            "Google Flow JSON",
        ]
    )

    with tabs[0]:
        st.subheader("Campaign Generator")
        st.write("Generate a complete marketing campaign package from one business brief.")

        with st.form("campaign_form"):
            col1, col2 = st.columns(2)

            with col1:
                business_name = st.text_input("Business name")
                industry = st.text_input("Industry")
                product_service = st.text_input("Product or service")
                target_customer = st.text_input("Target customer")
                city = st.text_input("City")
                budget = st.text_input("Budget")

            with col2:
                goal = st.selectbox(
                    "Campaign goal",
                    [
                        "leads",
                        "sales",
                        "awareness",
                        "bookings",
                        "admissions",
                        "consultations",
                    ],
                )
                website_or_phone = st.text_input("Website or phone")
                brand_tone = st.selectbox(
                    "Brand tone",
                    ["premium", "friendly", "bold", "professional", "luxury", "youthful"],
                )
                offer_details = st.text_area("Offer details")
                customer_problem = st.text_area("Main customer problem")
                proof_or_credibility = st.text_area("Proof or credibility")

            submitted = st.form_submit_button("Generate Campaign")

        if submitted:
            payload = {
                "business_name": business_name,
                "industry": industry,
                "product_service": product_service,
                "target_customer": target_customer,
                "city": city,
                "budget": budget,
                "goal": goal,
                "website_or_phone": website_or_phone,
                "brand_tone": brand_tone,
                "offer_details": offer_details,
                "customer_problem": customer_problem,
                "proof_or_credibility": proof_or_credibility,
            }

            try:
                business_input = build_business_input(payload)
            except Exception as exc:
                st.error(f"Please complete the form correctly: {exc}")
            else:
                with st.spinner("Generating your campaign..."):
                    source_label = "backend API"
                    try:
                        result = post_json(CAMPAIGN_API_URL, business_input.model_dump())
                    except Exception:
                        source_label = "local fallback"
                        result = generate_campaign_locally(business_input.model_dump())

                st.session_state["last_campaign_result"] = result
                st.success(f"Campaign generated using the {source_label}.")
                render_campaign_sections(result)
                st.download_button(
                    label="Download complete campaign JSON",
                    data=json.dumps(result, indent=2),
                    file_name="ai_growth_engine_campaign.json",
                    mime="application/json",
                )

        if "last_campaign_result" in st.session_state and not submitted:
            render_campaign_sections(st.session_state["last_campaign_result"])

    with tabs[1]:
        st.subheader("Lead Capture CRM")
        st.write("Capture incoming leads in a simple CSV-based CRM.")

        with st.form("lead_form"):
            lead_name = st.text_input("Lead name")
            phone = st.text_input("Phone")
            email = st.text_input("Email")
            source = st.text_input("Source")
            interest_level = st.selectbox("Interest level", ["Hot", "Warm", "Cold"])
            notes = st.text_area("Notes")
            save_lead_clicked = st.form_submit_button("Save Lead")

        if save_lead_clicked:
            payload = {
                "lead_name": lead_name,
                "phone": phone,
                "email": email,
                "source": source,
                "interest_level": interest_level,
                "notes": notes,
            }
            try:
                lead = build_lead_input(payload)
                save_lead(lead.model_dump())
            except Exception as exc:
                st.error(f"Could not save lead: {exc}")
            else:
                st.success("Lead saved to data/leads.csv")

        leads = get_leads()
        st.dataframe(leads, use_container_width=True)

    with tabs[2]:
        st.subheader("Performance Tracker")
        st.write("Log campaign metrics and review key efficiency numbers instantly.")

        with st.form("performance_form"):
            col1, col2 = st.columns(2)

            with col1:
                campaign_name = st.text_input("Campaign name")
                platform = st.selectbox(
                    "Platform",
                    ["Meta Ads", "Google Ads", "Instagram", "Facebook", "LinkedIn", "Other"],
                )
                impressions = st.number_input("Impressions", min_value=0, step=1)
                clicks = st.number_input("Clicks", min_value=0, step=1)

            with col2:
                leads_count = st.number_input("Leads", min_value=0, step=1)
                spend = st.number_input("Spend", min_value=0.0, step=1.0, format="%.2f")
                sales_or_admissions = st.number_input(
                    "Sales or admissions", min_value=0, step=1
                )
                save_performance_clicked = st.form_submit_button("Save Performance")

        current_metrics: Dict[str, float] | None = None
        if save_performance_clicked:
            payload = {
                "campaign_name": campaign_name,
                "platform": platform,
                "impressions": int(impressions),
                "clicks": int(clicks),
                "leads": int(leads_count),
                "spend": float(spend),
                "sales_or_admissions": int(sales_or_admissions),
            }
            try:
                performance_input = build_performance_input(payload)
                save_performance(performance_input.model_dump())
                current_metrics = calculate_performance_metrics(performance_input)
            except Exception as exc:
                st.error(f"Could not save performance data: {exc}")
            else:
                st.success("Performance saved to data/performance.csv")

        if current_metrics:
            c1, c2, c3, c4 = st.columns(4)
            with c1:
                render_key_metric("CTR", current_metrics["ctr"], "%")
            with c2:
                render_key_metric("CPL", current_metrics["cpl"])
            with c3:
                render_key_metric("Conversion Rate", current_metrics["conversion_rate"], "%")
            with c4:
                render_key_metric(
                    "Cost per Sale/Admission",
                    current_metrics["cost_per_sale_or_admission"],
                )

        st.subheader("Saved Performance Rows")
        st.dataframe(get_performance_rows(), use_container_width=True)

    with tabs[3]:
        st.subheader("Optimization Agent")
        st.write("Turn campaign metrics into a focused optimization plan.")

        with st.form("optimization_form"):
            col1, col2 = st.columns(2)

            with col1:
                opt_campaign_name = st.text_input("Campaign name", key="opt_campaign_name")
                opt_platform = st.selectbox(
                    "Platform",
                    ["Meta Ads", "Google Ads", "Instagram", "Facebook", "LinkedIn", "Other"],
                    key="opt_platform",
                )
                opt_impressions = st.number_input(
                    "Impressions", min_value=0, step=1, key="opt_impressions"
                )
                opt_clicks = st.number_input("Clicks", min_value=0, step=1, key="opt_clicks")

            with col2:
                opt_leads = st.number_input("Leads", min_value=0, step=1, key="opt_leads")
                opt_spend = st.number_input(
                    "Spend", min_value=0.0, step=1.0, format="%.2f", key="opt_spend"
                )
                opt_sales = st.number_input(
                    "Sales or admissions", min_value=0, step=1, key="opt_sales"
                )
                optimize_clicked = st.form_submit_button("Optimize Campaign")

        if optimize_clicked:
            payload = {
                "campaign_name": opt_campaign_name,
                "platform": opt_platform,
                "impressions": int(opt_impressions),
                "clicks": int(opt_clicks),
                "leads": int(opt_leads),
                "spend": float(opt_spend),
                "sales_or_admissions": int(opt_sales),
            }
            try:
                performance_input = build_performance_input(payload)
            except Exception as exc:
                st.error(f"Please complete the optimization form correctly: {exc}")
            else:
                with st.spinner("Analyzing performance..."):
                    source_label = "backend API"
                    try:
                        result = post_json(OPTIMIZE_API_URL, performance_input.model_dump())
                    except Exception:
                        source_label = "local fallback"
                        result = optimize_campaign_locally(performance_input.model_dump())

                st.session_state["last_optimization_result"] = result
                st.success(f"Optimization generated using the {source_label}.")
                render_json_block(result)

        if "last_optimization_result" in st.session_state and not optimize_clicked:
            render_json_block(st.session_state["last_optimization_result"])

    with tabs[4]:
        st.subheader("Google Flow JSON")
        st.write("Preview and export the latest Google Flow-ready ad creative JSON.")

        last_campaign = st.session_state.get("last_campaign_result")
        if last_campaign:
            flow_json = last_campaign["flow_json"]
            render_json_block(flow_json)
            st.download_button(
                label="Download Google Flow JSON",
                data=json.dumps(flow_json, indent=2),
                file_name="google_flow_ad.json",
                mime="application/json",
            )
        else:
            st.info("Generate a campaign first to preview and download Google Flow JSON.")


if __name__ == "__main__":
    app()
