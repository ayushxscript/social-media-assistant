from fastapi.testclient import TestClient

from app.api.routes import calendar as calendar_route
from app.core.llm_client import LLMError
from app.main import app
from app.modules.content_calendar.schemas import CalendarPost

client = TestClient(app)

VALID = {
    "business_name": "Fresh Bites Cafe",
    "business_type": "Cafe",
    "target_audience": "College students",
    "platform": "Instagram",
    "goal": "Increase footfall",
    "start_date": "2026-12-21",
    "end_date": "2026-12-27",
    "posts_per_week": 4,
}


def fake_calendar(request):
    return [
        CalendarPost(
            date="2026-12-21",
            platform="Instagram",
            post_type="Reel",
            topic="Study spot",
            idea="Show the cafe",
            call_to_action="Visit us",
        )
    ]


def fake_failure(request):
    raise LLMError("Gemini is busy right now.")


def use_fakes(monkeypatch, generator):
    # fake Gemini and fake saving, so the test is fast and the history stays clean
    monkeypatch.setattr(calendar_route, "generate_calendar", generator)
    monkeypatch.setattr(calendar_route, "save_history", lambda *args: 1)


def test_generate_calendar(monkeypatch):
    use_fakes(monkeypatch, fake_calendar)
    response = client.post("/calendar/generate", json=VALID)
    assert response.status_code == 200
    assert len(response.json()["posts"]) == 1


def test_empty_business_name_is_rejected():
    response = client.post("/calendar/generate", json={**VALID, "business_name": ""})
    assert response.status_code == 422


def test_end_date_before_start_date_is_rejected():
    response = client.post("/calendar/generate", json={**VALID, "end_date": "2026-12-10"})
    assert response.status_code == 422


def test_too_many_days_is_rejected():
    response = client.post("/calendar/generate", json={**VALID, "end_date": "2027-03-01"})
    assert response.status_code == 422


def test_gemini_failure_gives_clear_message(monkeypatch):
    use_fakes(monkeypatch, fake_failure)
    response = client.post("/calendar/generate", json=VALID)
    assert response.status_code == 502
    assert "Gemini" in response.json()["detail"]