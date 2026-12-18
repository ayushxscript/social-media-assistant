from fastapi import APIRouter, HTTPException

from app.core.llm_client import LLMError
from app.database import repository
from app.modules.caption_generator.schemas import CaptionRequest, CaptionResponse, CaptionUpdate
from app.modules.caption_generator.service import clean_hashtags, generate_captions

router = APIRouter()


@router.post("/generate", response_model=CaptionResponse)
def generate(request: CaptionRequest):
    try:
        return generate_captions(request)
    except LLMError as error:
        raise HTTPException(status_code=502, detail=str(error))


@router.put("/{caption_id}")
def save_changes(caption_id: int, changes: CaptionUpdate):
    hashtags = clean_hashtags(changes.hashtags)
    if not hashtags:
        raise HTTPException(status_code=422, detail="Add at least one hashtag.")
    saved = repository.update_caption(caption_id, changes.caption, hashtags, changes.cta, changes.status)
    if not saved:
        raise HTTPException(status_code=404, detail="Caption not found.")
    return {"message": "Caption saved."}
