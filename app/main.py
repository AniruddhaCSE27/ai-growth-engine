from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.agents.creative_agent import CreativeAgent
from app.agents.email_agent import EmailAgent
from app.agents.flow_json_agent import FlowJsonAgent
from app.agents.funnel_agent import FunnelAgent
from app.agents.optimization_agent import OptimizationAgent
from app.agents.strategy_agent import StrategyAgent
from app.models.schemas import (
    BusinessInput,
    CampaignOutput,
    CampaignPerformanceInput,
    OptimizationOutput,
)
from app.services.csv_service import initialize_data_files
from app.services.llm_service import LLMService
from app.utils.prompts import build_checklist_prompt

app = FastAPI(title="AI Growth Engine", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def generate_campaign_package(data: BusinessInput) -> CampaignOutput:
    """Run all agents and return one combined campaign payload."""

    llm_service = LLMService()

    strategy_agent = StrategyAgent(llm_service)
    creative_agent = CreativeAgent(llm_service)
    funnel_agent = FunnelAgent(llm_service)
    email_agent = EmailAgent(llm_service)
    flow_json_agent = FlowJsonAgent(llm_service)

    strategy = strategy_agent.run(data)
    creative = creative_agent.run(data)
    funnel = funnel_agent.run(data)
    emails = email_agent.run(data)
    flow_json = flow_json_agent.run(data)
    checklist = llm_service.generate_json(build_checklist_prompt(data))

    return CampaignOutput(
        strategy=strategy,
        creative=creative,
        funnel=funnel,
        emails=emails,
        flow_json=flow_json,
        checklist=checklist,
    )


def generate_optimization_package(
    data: CampaignPerformanceInput,
) -> OptimizationOutput:
    """Run the optimization agent for performance improvement advice."""

    llm_service = LLMService()
    optimization_agent = OptimizationAgent(llm_service)
    result = optimization_agent.run(data)
    return OptimizationOutput(**result)


initialize_data_files()


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok", "project": "AI Growth Engine"}


@app.post("/generate-campaign", response_model=CampaignOutput)
def generate_campaign(data: BusinessInput) -> CampaignOutput:
    try:
        return generate_campaign_package(data)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error while generating campaign: {exc}",
        ) from exc


@app.post("/optimize-campaign", response_model=OptimizationOutput)
def optimize_campaign(data: CampaignPerformanceInput) -> OptimizationOutput:
    try:
        return generate_optimization_package(data)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error while optimizing campaign: {exc}",
        ) from exc
