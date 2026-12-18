from fastapi.testclient import TestClient

from app.api.routes import sentiment as sentiment_route
from app.main import app
from app.modules.sentiment_analysis.preprocessing import LABELS

client = TestClient(app)


def no_saving(monkeypatch):
    monkeypatch.setattr(sentiment_route, "save_history", lambda *args: 1)


def test_predict_comments(monkeypatch):
    no_saving(monkeypatch)
    comments = ["Loved the new menu!", "Worst service ever", "The cafe opens at 9 am."]
    response = client.post("/sentiment/predict", json={"comments": comments})
    assert response.status_code == 200

    data = response.json()
    assert len(data["results"]) == 3
    for item in data["results"]:
        assert item["label"] in LABELS
        assert 0 <= item["confidence"] <= 1
    assert sum(data["counts"].values()) == 3


def test_empty_list_is_rejected(monkeypatch):
    no_saving(monkeypatch)
    response = client.post("/sentiment/predict", json={"comments": []})
    assert response.status_code == 422


def test_blank_comments_are_rejected(monkeypatch):
    no_saving(monkeypatch)
    response = client.post("/sentiment/predict", json={"comments": ["   ", ""]})
    assert response.status_code == 422


def test_wrong_input_type_is_rejected():
    response = client.post("/sentiment/predict", json={"comments": "not a list"})
    assert response.status_code == 422
    