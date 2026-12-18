from fastapi import APIRouter, HTTPException

from app.core.llm_client import LLMError
from app.database.repository import save_history
from app.modules.content_calendar.schemas import CalendarRequest, CalendarResponse
from app.modules.content_calendar.service import generate_calendar

router = APIRouter(prefix="/calendar", tags=["Content Calendar"])


@router.post("/generate", response_model=CalendarResponse)
def generate(request: CalendarRequest):
    try:
        posts = generate_calendar(request)
    except LLMError as error:
        # a clear message instead of a crash
        raise HTTPException(status_code=502, detail=str(error))

    result = {"posts": [post.model_dump() for post in posts]}
    save_history("calendar", request.model_dump(mode="json"), result)
    return result