import os

import requests

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")
PLATFORMS = ["Instagram", "Facebook", "LinkedIn", "X", "YouTube"]
TONES = ["Friendly", "Professional", "Youthful", "Informative", "Caring", "Funny"]


def call_api(method, path, **kwargs):
    """Call the backend. Returns (data, error). One of them is always None."""
    try:
        response = requests.request(method, API_URL + path, timeout=60, **kwargs)
    except requests.exceptions.ConnectionError:
        return None, "Cannot reach the API. Start it first with: python run.py api"
    except requests.exceptions.Timeout:
        return None, "The API took too long to answer. Please try again."

    if response.status_code >= 400:
        try:
            detail = response.json().get("detail")
        except ValueError:
            detail = response.text
        # FastAPI sends a list when the input is not valid
        if isinstance(detail, list):
            detail = "; ".join(
                "{}: {}".format(".".join(str(p) for p in d["loc"][1:]), d["msg"]) for d in detail
            )
        return None, f"Error {response.status_code}: {detail}"

    return response.json(), None


def pick(options, value):
    """Index of value in options (0 if it is not there). Used to pre-select a box."""
    return options.index(value) if value in options else 0
