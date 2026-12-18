from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.database import repository

router = APIRouter()


class ProfileIn(BaseModel):
    name: str = Field(min_length=2, max_length=200)
    description: str = Field(min_length=5, max_length=1000)
    audience: str = Field(min_length=3, max_length=300)
    tone: str = Field(default="Friendly", max_length=100)
    platform: Literal["Instagram", "Facebook", "LinkedIn", "X", "YouTube"]


@router.post("")
def save_profile(profile: ProfileIn):
    return repository.save_profile(profile.model_dump())


@router.get("")
def get_profile():
    return repository.get_latest_profile()
