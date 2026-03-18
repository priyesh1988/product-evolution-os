from __future__ import annotations

from typing import Dict, List

from .models import JourneyEvent


RECOMMENDATION_MAP = {
    "onboarding": "Reduce onboarding steps and improve first-value guidance",
    "checkout": "Simplify checkout flow and remove avoidable blockers",
    "search": "Improve result relevance and empty-state guidance",
    "activation": "Improve first-session guidance and feature discoverability",
}


def friction_score(event: JourneyEvent) -> float:
    users_normalized = min(event.users / 1000.0, 1.0)
    ticket_pressure = min(event.support_tickets / 100.0, 1.0)
    score = (
        (1 - event.completion_rate) * 0.35
        + event.dropoff_rate * 0.30
        + ticket_pressure * 0.20
        + (1 - event.sentiment) * 0.10
        + users_normalized * 0.05
    )
    return round(min(max(score, 0.0), 1.0), 3)


def summarize(events: List[JourneyEvent]) -> Dict[str, object]:
    analyzed = []
    for event in events:
        analyzed.append(
            {
                "journey": event.journey,
                "users": event.users,
                "friction_score": friction_score(event),
                "completion_rate": event.completion_rate,
                "dropoff_rate": event.dropoff_rate,
                "support_tickets": event.support_tickets,
                "sentiment": event.sentiment,
            }
        )

    analyzed.sort(key=lambda item: item["friction_score"], reverse=True)
    return {
        "journeys": analyzed,
        "highest_friction_journey": analyzed[0]["journey"] if analyzed else None,
    }


def recommend(events: List[JourneyEvent]) -> Dict[str, List[Dict[str, object]]]:
    analysis = summarize(events)["journeys"]
    opportunities = []
    for item in analysis:
        journey = item["journey"]
        default_action = "Improve workflow clarity, reduce friction, and validate with controlled rollout"
        action = RECOMMENDATION_MAP.get(journey.lower(), default_action)
        impact = _impact_statement(item["friction_score"])
        opportunities.append(
            {
                "journey": journey,
                "friction_score": item["friction_score"],
                "recommended_action": action,
                "expected_impact": impact,
            }
        )
    return {"top_opportunities": opportunities}


def _impact_statement(score: float) -> str:
    if score >= 0.7:
        return "High potential to improve adoption, completion, and user satisfaction"
    if score >= 0.5:
        return "Moderate potential to reduce friction and improve conversion"
    return "Incremental optimization opportunity"
