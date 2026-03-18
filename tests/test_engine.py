from app.engine import recommend, summarize
from app.models import JourneyEvent, Proposal
from app.simulator import simulate


def sample_events():
    return [
        JourneyEvent(
            journey="onboarding",
            users=1000,
            completion_rate=0.52,
            dropoff_rate=0.48,
            support_tickets=61,
            sentiment=0.41,
        ),
        JourneyEvent(
            journey="checkout",
            users=800,
            completion_rate=0.63,
            dropoff_rate=0.37,
            support_tickets=34,
            sentiment=0.58,
        ),
    ]


def test_recommendation_prioritizes_high_friction_journey():
    result = recommend(sample_events())
    assert result["top_opportunities"][0]["journey"] == "onboarding"
    assert "Reduce onboarding steps" in result["top_opportunities"][0]["recommended_action"]


def test_simulation_improves_target_metrics():
    proposal = Proposal(
        name="Better onboarding",
        focus_journey="onboarding",
        expected_completion_lift=0.12,
        expected_dropoff_reduction=0.10,
        expected_sentiment_lift=0.14,
    )
    result = simulate(sample_events(), proposal)
    assert result["after"]["completion_rate"] > result["before"]["completion_rate"]
    assert result["after"]["dropoff_rate"] < result["before"]["dropoff_rate"]
