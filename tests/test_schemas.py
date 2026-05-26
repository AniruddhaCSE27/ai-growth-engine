from pydantic import ValidationError

from app.models.schemas import BusinessInput


def test_business_input_validation_success() -> None:
    payload = {
        "business_name": "Bright Dental Studio",
        "industry": "Dental Care",
        "product_service": "Invisalign consultations",
        "target_customer": "Working professionals aged 25 to 40",
        "city": "Mumbai",
        "budget": "₹60,000 per month",
        "goal": "consultations",
        "website_or_phone": "https://brightdental.example",
        "brand_tone": "premium",
        "offer_details": "Free smile assessment for new patients",
        "customer_problem": "They want straighter teeth without metal braces",
        "proof_or_credibility": "500+ successful smile makeover cases",
    }

    result = BusinessInput(**payload)

    assert result.business_name == "Bright Dental Studio"
    assert result.goal == "consultations"


def test_business_input_validation_failure() -> None:
    payload = {
        "business_name": "",
        "industry": "Dental Care",
        "product_service": "Invisalign consultations",
        "target_customer": "Working professionals aged 25 to 40",
        "city": "Mumbai",
        "budget": "₹60,000 per month",
        "goal": "consultations",
        "website_or_phone": "https://brightdental.example",
        "brand_tone": "premium",
        "offer_details": "Free smile assessment for new patients",
        "customer_problem": "They want straighter teeth without metal braces",
        "proof_or_credibility": "500+ successful smile makeover cases",
    }

    try:
        BusinessInput(**payload)
    except ValidationError:
        assert True
    else:
        assert False, "ValidationError was expected for an empty business_name."
