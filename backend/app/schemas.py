from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class TripCreate(BaseModel):
    destination: str
    budget: int
    days: int
    interests: Optional[str] = None
    travel_style: Optional[str] = None


class TripResponse(BaseModel):
    id: int
    destination: str
    budget: int
    days: int
    interests: Optional[str] = None
    travel_style: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True