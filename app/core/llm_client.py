import json
import logging
import time

from google import genai
from google.genai import types

from app.config import GEMINI_API_KEY, GEMINI_MODEL, LLM_TIMEOUT_SECONDS

logger = logging.getLogger(__name__)

MAX_ATTEMPTS = 4


class LLMError(Exception):
    """Raised when the Gemini call fails."""


def get_client():
    if not GEMINI_API_KEY:
        raise LLMError("GEMINI_API_KEY is missing. Add it to the .env file.")
    # the timeout is in milliseconds
    options = types.HttpOptions(timeout=LLM_TIMEOUT_SECONDS * 1000)
    return genai.Client(api_key=GEMINI_API_KEY, http_options=options)


def ask_gemini(prompt):
    """Send a prompt and return the answer as text. Retries if Gemini is busy."""
    client = get_client()
    last_error = None

    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            response = client.models.generate_content(model=GEMINI_MODEL, contents=prompt)
        except Exception as error:
            last_error = error
            logger.warning("Gemini attempt %s of %s failed: %s", attempt, MAX_ATTEMPTS, error)
            if attempt < MAX_ATTEMPTS:
                time.sleep(5 * attempt)  # wait 5s, 10s, 15s
            continue

        if not response.text:
            raise LLMError("Gemini returned an empty answer.")
        return response.text

    raise LLMError("Gemini is busy right now. Please try again in a minute. (" + str(last_error) + ")")


def ask_gemini_json(prompt):
    """Send a prompt and return the answer as Python data (a dict or list)."""
    text = ask_gemini(prompt).strip()

    # sometimes the answer comes inside ```json ... ``` marks, remove them
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:]

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        logger.error("Gemini did not return valid JSON")
        raise LLMError("Gemini did not return valid JSON. Please try again.")