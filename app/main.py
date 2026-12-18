from fastapi import FastAPI

from app.api.routes import calendar, captions, sentiment
from app.core.logging_config import setup_logging
from app.database.connection import init_db
from app.database.repository import get_history

setup_logging()
init_db()

app = FastAPI(title="AI Social Media Marketing Assistant")
app.include_router(calendar.router)
app.include_router(captions.router)
app.include_router(sentiment.router)


@app.get("/history")
def history(module: str = None, limit: int = 50):
    return get_history(module, limit)


@app.get("/")
def home():
    return {"message": "AI Social Media Marketing Assistant is running"}