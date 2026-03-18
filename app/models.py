from typing import List
from pydantic import BaseModel, Field


class JourneyEvent(BaseModel):
    journey: str = Field(..., description="Journey or product flow name")
    users: int = Field(..., ge=0)
    completion_rate: float = Field(..., ge=0, le=1)
    dropoff_rate: float = Field(..., ge=0, le=1)
    support_tickets: int = Field(..., ge=0)
    sentiment: float = Field(..., ge=0, le=1)


class AnalyzeRequest(BaseModel):
    events: List[JourneyEvent]


class Proposal(BaseModel):
    name: str
    focus_journey: str
    expected_completion_lift: float = Field(..., ge=0, le=1)
    expected_dropoff_reduction: float = Field(..., ge=0, le=1)
    expected_sentiment_lift: float = Field(..., ge=0, le=1)


class SimulateRequest(BaseModel):
    events: List[JourneyEvent]
    proposal: Proposal
