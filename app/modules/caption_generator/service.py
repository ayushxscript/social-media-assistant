import logging

from app.core.llm_client import LLMError, ask_gemini_json
from app.core.prompts import build_caption_prompt
from app.modules.caption_generator.schemas import CaptionOption

logger = logging.getLogger(__name__)


def clean_hashtags(tags):
    """Make every hashtag start with # and remove duplicates and spaces."""
    cleaned = []
    for tag in tags:
        tag = str(tag).strip().replace(" ", "")
        if not tag:
            continue
        if not tag.startswith("#"):
            tag = "#" + tag
        if tag.lower() not in [item.lower() for item in cleaned]:
            cleaned.append(tag)
    return cleaned


def generate_captions(request):
    """Return a list of CaptionOption made by Gemini."""
    data = ask_gemini_json(build_caption_prompt(request))

    # sometimes Gemini wraps the list inside {"captions": [...]}
    if isinstance(data, dict):
        data = data.get("captions", [])

    options = []
    for item in data:
        try:
            options.append(
                CaptionOption(
                    caption=str(item["caption"]).strip(),
                    hashtags=clean_hashtags(item.get("hashtags", [])),
                )
            )
        except Exception as error:
            logger.warning("Skipped a bad caption: %s", error)

    if not options:
        raise LLMError("Gemini gave no usable captions. Please try again.")

    return options[: request.num_options]