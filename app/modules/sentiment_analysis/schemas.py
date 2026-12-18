from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints

Comment = Annotated[str, StringConstraints(max_length=1000)]


class SentimentRequest(BaseModel):
    comments: list[Comment] = Field(min_length=1, max_length=500)


class SentimentItem(BaseModel):
    comment: str
    label: str
    confidence: float


class SentimentResponse(BaseModel):
    run_id: int
    total: int
    positive: int
    negative: int
    neutral: int
    observation: str
    results: list[SentimentItem]
