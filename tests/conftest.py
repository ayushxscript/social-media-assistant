import os
import tempfile

# use a temporary database for the tests (set BEFORE the app is imported)
_temp_db = os.path.join(tempfile.mkdtemp(), "test.db").replace("\\", "/")
os.environ["DATABASE_URL"] = "sqlite:///" + _temp_db

import pytest
from fastapi.testclient import TestClient

from app.config import MODEL_PATH
from app.main import app
from app.modules.sentiment_analysis.train import train_model


@pytest.fixture(scope="session")
def client():
    # make sure the sentiment model exists
    if not MODEL_PATH.exists():
        train_model()
    return TestClient(app)
