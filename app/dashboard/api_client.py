import os

import requests

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")


class ApiError(Exception):
    """Raised when the API call fails."""


def call_api(method, path, payload=None, params=None):
    try:
        response = requests.request(
            method, API_URL + path, json=payload, params=params, timeout=150
        )
    except requests.exceptions.ConnectionError:
        raise ApiError("Cannot reach the API. Start it with: uvicorn app.main:app --reload")
    except requests.exceptions.Timeout:
        raise ApiError("The request took too long. Please try again.")

    if response.status_code != 200:
        try:
            detail = response.json().get("detail")
        except Exception:
            detail = response.text
        if isinstance(detail, list):  # input check errors
            detail = "; ".join(str(item.get("msg", "")) for item in detail)
        raise ApiError(str(detail))

    return response.json()