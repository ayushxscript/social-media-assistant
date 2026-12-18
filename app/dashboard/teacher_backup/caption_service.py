from pydantic import ValidationError

from app.core.llm_client import LLMError, ask_gemini_json
from app.core.prompts import build_caption_prompt
from app.database import repository
from app.modules.caption_generator.schemas import CaptionDraftIn, CaptionResponse


def clean_hashtags(tags):
    """Make sure every hashtag starts with # and has no spaces."""
    cleaned = []
    for tag in tags:
        tag = str(tag).strip().replace(" ", "")
        if tag.strip("#"):
            cleaned.append("#" + tag.lstrip("#"))
    return cleaned


def generate_captions(request):
    prompt = build_caption_prompt(request)
    answer = ask_gemini_json(prompt)

    raw_drafts = answer.get("drafts") if isinstance(answer, dict) else None
    if not raw_drafts or not isinstance(raw_drafts, list):
        raise LLMError("Gemini did not return any captions. Please try again.")

    try:
        drafts = []
        for item in raw_drafts:
            item["hashtags"] = clean_hashtags(item.get("hashtags", []))
            drafts.append(CaptionDraftIn(**item))
    except (ValidationError, TypeError, AttributeError):
        raise LLMError("Gemini returned captions with missing fields. Please try again.")

    saved = repository.save_captions(request, drafts[: request.variations])
    return CaptionResponse(drafts=saved)
