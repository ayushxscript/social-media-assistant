from fastapi import APIRouter, HTTPException

from app.core.llm_client import LLMError
from app.database.repository import save_history
from app.modules.caption_generator.schemas import CaptionRequest, CaptionResponse
from app.modules.caption_generator.service import generate_captions

router = APIRouter(prefix="/captions", tags=["Captions"])


@router.post("/generate", response_model=CaptionResponse)
def generate(request: CaptionRequest):
    try:
        options = generate_captions(request)
    except LLMError as error:
        raise HTTPException(status_code=502, detail=str(error))

    result = {"captions": [option.model_dump() for option in options]}
    save_history("captions", request.model_dump(mode="json"), result)
    return result