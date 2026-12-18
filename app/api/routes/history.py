from fastapi import APIRouter

from app.database import repository

router = APIRouter()


@router.get("/calendars")
def calendars():
    return repository.list_calendars()


@router.get("/captions")
def captions():
    return repository.list_captions()


@router.get("/sentiment")
def sentiment_runs():
    return repository.list_sentiment_runs()


@router.get("/sentiment/{run_id}")
def sentiment_results(run_id: int):
    return repository.get_sentiment_results(run_id)
