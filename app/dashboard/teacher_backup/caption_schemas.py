from typing import Literal, Optional

from pydantic import BaseModel, Field

Platform = Literal["Instagram", "Facebook", "LinkedIn", "X", "YouTube"]


class CaptionRequest(BaseModel):
    business_name: str = Field(min_length=2, max_length=200)
    business_details: str = Field(min_length=5, max_length=1000)
    platform: Platform
    topic: str = Field(min_length=3, max_length=300)
    audience: str = Field(min_length=3, max_length=300)
    tone: str = Field(default="Friendly", max_length=100)
    goal: str = Field(min_length=3, max_length=300)
    keywords: Optional[str] = Field(default=None, max_length=300)
    variations: int = Field(default=3, ge=1, le=5)


class CaptionDraftIn(BaseModel):
    """One draft as Gemini sends it."""
    caption: str = Field(min_length=3)
    hashtags: list[str] = Field(min_length=1)
    cta: str = Field(min_length=2)


class CaptionDraftOut(BaseModel):
    id: int
    caption: str
    hashtags: list[str]
    cta: str
    status: str


class CaptionResponse(BaseModel):
    drafts: list[CaptionDraftOut]


class CaptionUpdate(BaseModel):
    caption: str = Field(min_length=3)
    hashtags: list[str] = Field(min_length=1)
    cta: str = Field(min_length=2)
    status: Literal["draft", "approved"] = "approved"
