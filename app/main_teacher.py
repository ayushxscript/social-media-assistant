from fastapi import FastAPI

from app.api.routes import calendar, captions, history, profile, sentiment
from app.core.logging_config import setup_logging
from app.database.connection import init_db

setup_logging()
init_db()

app = FastAPI(title="AI Social Media Marketing Assistant")

app.include_router(profile.router, prefix="/api/profile", tags=["Business profile"])
app.include_router(calendar.router, prefix="/api/calendar", tags=["Content calendar"])
app.include_router(captions.router, prefix="/api/captions", tags=["Captions"])
app.include_router(sentiment.router, prefix="/api/sentiment", tags=["Sentiment"])
app.include_router(history.router, prefix="/api/history", tags=["History"])


@app.get("/")
def home():
    return {"message": "Social Media Assistant API is running. Open /docs to try it."}
