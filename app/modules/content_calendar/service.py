import logging

from app.core.llm_client import ask_gemini_json, LLMError
from app.core.prompts import build_calendar_prompt
from app.modules.content_calendar.schemas import CalendarPost

logger = logging.getLogger(__name__)


def generate_calendar(request):
    """Return a list of CalendarPost made by Gemini."""
    prompt = build_calendar_prompt(request)
    data = ask_gemini_json(prompt)

    # sometimes Gemini wraps the list inside {"posts": [...]}
    if isinstance(data, dict):
        data = data.get("posts", [])

    posts = []
    for item in data:
        try:
            posts.append(CalendarPost(**item))
        except Exception as error:
            logger.warning("Skipped a bad post: %s", error)

    if not posts:
        raise LLMError("Gemini gave no usable posts. Please try again.")

    posts.sort(key=lambda post: post.date)
    return posts