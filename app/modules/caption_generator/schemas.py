from typing import List

from pydantic import BaseModel, Field


class CaptionRequest(BaseModel):
    business_name: str = Field(min_length=2)
    topic: str = Field(min_length=2)
    platform: str
    tone: str
    num_options: int = Field(default=3, ge=1, le=5)


class CaptionOption(BaseModel):
    caption: str
    hashtags: List[str]


class CaptionResponse(BaseModel):
    captions: List[CaptionOption]