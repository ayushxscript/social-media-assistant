from datetime import date
from typing import List

from pydantic import BaseModel, Field, model_validator


class CalendarRequest(BaseModel):
    business_name: str = Field(min_length=2)
    business_type: str = Field(min_length=2)
    target_audience: str = Field(min_length=2)
    platform: str
    goal: str
    start_date: date
    end_date: date
    posts_per_week: int = Field(default=3, ge=1, le=14)

    @model_validator(mode="after")
    def check_dates(self):
        if self.end_date < self.start_date:
            raise ValueError("End date must be after the start date.")
        if (self.end_date - self.start_date).days > 30:
            raise ValueError("Please choose a period of 31 days or less.")
        return self


class CalendarPost(BaseModel):
    date: str
    platform: str
    post_type: str
    topic: str
    idea: str
    call_to_action: str


class CalendarResponse(BaseModel):
    posts: List[CalendarPost]