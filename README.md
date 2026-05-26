# AI Growth Engine

AI Growth Engine is now a Version 2 AI Marketing System built with Python, FastAPI, Streamlit, and the OpenAI API. It goes beyond campaign generation by adding lead capture, CSV-based CRM storage, performance tracking, and an optimization agent that turns raw metrics into action steps.

## Overview

This project helps freelancers, agencies, founders, and small businesses move from marketing ideas to lightweight execution. The system accepts business details, generates a complete campaign package, stores incoming leads, tracks campaign performance, and recommends what to improve next.

## Version 2 Features

- Multi-agent campaign generation with strategy, creatives, funnel planning, emails, checklist, and Google Flow JSON
- Lead Capture CRM with CSV storage in `data/leads.csv`
- Performance Tracker with CSV storage in `data/performance.csv`
- Safe metric calculations for CTR, CPL, conversion rate, and cost per sale or admission
- Optimization Agent for budget, creative, and funnel recommendations
- FastAPI endpoints for campaign generation and campaign optimization
- Streamlit workspace with five product-style tabs
- Backend-first execution with local fallback for AI generation when the API is offline

## How Lead CRM Works

The Lead CRM tab collects:

- Lead name
- Phone
- Email
- Source
- Interest level
- Notes

When you click `Save Lead`, the lead is appended to `data/leads.csv`, a success message appears, and the full lead table is shown directly in Streamlit.

## How Performance Tracking Works

The Performance Tracker tab collects:

- Campaign name
- Platform
- Impressions
- Clicks
- Leads
- Spend
- Sales or admissions

When you click `Save Performance`, the row is stored in `data/performance.csv`. The app then calculates:

- CTR = `clicks / impressions * 100`
- CPL = `spend / leads`
- Conversion rate = `leads / clicks * 100`
- Cost per sale or admission = `spend / sales_or_admissions`

All divisions are handled safely, so zero values do not crash the app.

## How the Optimization Agent Works

The Optimization Agent reads campaign performance input and uses the OpenAI-powered agent system to return structured recommendations:

- `performance_summary`
- `problem_detected`
- `budget_recommendation`
- `creative_recommendation`
- `funnel_recommendation`
- `next_7_day_action_plan`

This makes it easy to review weak points and decide what to test next without manually diagnosing metrics.

## Architecture

Core backend modules:

- `StrategyAgent` for positioning, offer angle, audience, and objections
- `CreativeAgent` for hooks, captions, meta ads, and Meta Ads planning
- `FunnelAgent` for awareness, consideration, conversion, and landing page structure
- `EmailAgent` for five follow-up emails
- `FlowJsonAgent` for premium 4:5 Google Flow-ready ad JSON
- `OptimizationAgent` for performance-driven improvement suggestions
- `LLMService` for reusable JSON generation with the OpenAI SDK
- `csv_service.py` for CSV storage
- `metrics.py` for safe campaign calculations

## Folder Structure

```text
ai-growth-engine/
  app/
    __init__.py
    main.py
    agents/
      __init__.py
      strategy_agent.py
      creative_agent.py
      funnel_agent.py
      email_agent.py
      flow_json_agent.py
      optimization_agent.py
    models/
      __init__.py
      schemas.py
    services/
      __init__.py
      llm_service.py
      csv_service.py
    utils/
      __init__.py
      prompts.py
      metrics.py
  data/
    leads.csv
    performance.csv
  tests/
    conftest.py
    test_basic.py
    test_schemas.py
    test_version2.py
  streamlit_app.py
  requirements.txt
  .env.example
  AGENTS.md
  README.md
  run_api.py
```

## Setup Instructions for Windows PowerShell

```powershell
cd C:\python\ai-growth-engine
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and add your real OpenAI key:

```env
OPENAI_API_KEY=your_real_key_here
OPENAI_MODEL=gpt-4o-mini
```

## Run FastAPI

```powershell
cd C:\python\ai-growth-engine
.\.venv\Scripts\Activate.ps1
python run_api.py
```

FastAPI runs at `http://127.0.0.1:8000`.

## Run Streamlit

Open a second PowerShell window:

```powershell
cd C:\python\ai-growth-engine
.\.venv\Scripts\Activate.ps1
streamlit run .\streamlit_app.py
```

## New API Commands

Health check:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/health"
```

Generate a campaign:

```powershell
$body = @{
  business_name = "Bright Dental Studio"
  industry = "Dental Care"
  product_service = "Invisalign consultations"
  target_customer = "Working professionals aged 25 to 40"
  city = "Mumbai"
  budget = "60000 INR per month"
  goal = "consultations"
  website_or_phone = "https://brightdental.example"
  brand_tone = "premium"
  offer_details = "Free smile assessment for new patients"
  customer_problem = "They want straighter teeth without metal braces"
  proof_or_credibility = "500 plus successful smile makeover cases"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/generate-campaign" `
  -Method Post `
  -ContentType "application/json" `
  -Body $body
```

Optimize a campaign:

```powershell
$optimizationBody = @{
  campaign_name = "April Invisalign Leads"
  platform = "Meta Ads"
  impressions = 15000
  clicks = 210
  leads = 12
  spend = 8500
  sales_or_admissions = 3
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/optimize-campaign" `
  -Method Post `
  -ContentType "application/json" `
  -Body $optimizationBody
```

## Example Use Cases

- A freelancer generating a client campaign, then tracking live lead quality in one place
- A founder launching ads and using the optimization tab every week for recommendations
- A small agency storing basic CRM records before moving to a full database
- A consultant preparing Google Flow ad concepts and Meta planning outputs for presentations

## Testing and Verification

Run all checks with:

```powershell
cd C:\python\ai-growth-engine
.\.venv\Scripts\Activate.ps1
$files = Get-ChildItem -Recurse -Filter *.py | Select-Object -ExpandProperty FullName
python -m py_compile $files
pytest
python -c "import streamlit_app"
```

## Future Improvements

- Replace CSV storage with a database and authentication
- Add campaign history, status tracking, and reminders
- Support editable performance benchmarks by platform
- Add PDF or presentation export for client handoff
- Add more optimization logic based on historical trends

## Resume Bullet Points

- Built a Version 2 AI marketing system with FastAPI, Streamlit, OpenAI APIs, CSV-based CRM, and campaign performance tracking.
- Designed a modular multi-agent Python architecture for campaign generation, optimization, lead capture, and creative planning.
- Implemented structured JSON outputs, safe metric calculations, local fallback workflows, and Windows-friendly setup documentation.
