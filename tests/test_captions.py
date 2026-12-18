from fastapi.testclient import TestClient

from app.api.routes import captions as captions_route
from app.core.llm_client import LLMError
from app.main import app
from app.modules.caption_generator.schemas import CaptionOption
from app.modules.caption_generator.service import clean_hashtags

client = TestClient(app)

VALID = {
    "business_name": "Fresh Bites Cafe",
    "topic": "New winter menu",
    "platform": "Instagram",
    "tone": "Friendly",
    "num_options": 3,
}


def fake_captions(request):
    return [CaptionOption(caption="Warm up with us!", hashtags=["#cafe", "#winter"])]


def fake_failure(request):
    raise LLMError("Gemini is busy right now.")


def use_fakes(monkeypatch, generator):
    monkeypatch.setattr(captions_route, "generate_captions", generator)
    monkeypatch.setattr(captions_route, "save_history", lambda *args: 1)


def test_generate_captions(monkeypatch):
    use_fakes(monkeypatch, fake_captions)
    response = client.post("/captions/generate", json=VALID)
    assert response.status_code == 200
    assert response.json()["captions"][0]["hashtags"] == ["#cafe", "#winter"]


def test_missing_topic_is_rejected():
    response = client.post("/captions/generate", json={**VALID, "topic": ""})
    assert response.status_code == 422


def test_too_many_options_is_rejected():
    response = client.post("/captions/generate", json={**VALID, "num_options": 10})
    assert response.status_code == 422


def test_gemini_failure_gives_clear_message(monkeypatch):
    use_fakes(monkeypatch, fake_failure)
    response = client.post("/captions/generate", json=VALID)
    assert response.status_code == 502


def test_clean_hashtags():
    # adds #, removes spaces and removes duplicates
    assert clean_hashtags(["cafe", "#Cafe", " winter "]) == ["#cafe", "#winter"]