from __future__ import annotations

from typing import Dict, List

from .models import JourneyEvent, Proposal


def simulate(events: List[JourneyEvent], proposal: Proposal) -> Dict[str, object]:
    target = next((event for event in events if event.journey == proposal.focus_journey), None)
    if target is None:
        raise ValueError(f"Journey '{proposal.focus_journey}' not found")

    before = {
        "completion_rate": round(target.completion_rate, 3),
        "dropoff_rate": round(target.dropoff_rate, 3),
        "sentiment": round(target.sentiment, 3),
    }
    after = {
        "completion_rate": round(min(target.completion_rate + proposal.expected_completion_lift, 1.0), 3),
        "dropoff_rate": round(max(target.dropoff_rate - proposal.expected_dropoff_reduction, 0.0), 3),
        "sentiment": round(min(target.sentiment + proposal.expected_sentiment_lift, 1.0), 3),
    }

    return {
        "proposal_name": proposal.name,
        "focus_journey": proposal.focus_journey,
        "before": before,
        "after": after,
        "executive_summary": _executive_summary(before, after, proposal.focus_journey),
    }


def _executive_summary(before: Dict[str, float], after: Dict[str, float], journey: str) -> str:
    completion_gain = round((after["completion_rate"] - before["completion_rate"]) * 100, 1)
    dropoff_change = round((before["dropoff_rate"] - after["dropoff_rate"]) * 100, 1)
    sentiment_gain = round((after["sentiment"] - before["sentiment"]) * 100, 1)
    return (
        f"The proposed version for {journey} is likely to improve completion by {completion_gain} points, "
        f"reduce drop-off by {dropoff_change} points, and improve sentiment by {sentiment_gain} points."
    )
