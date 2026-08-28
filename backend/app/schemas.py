from pydantic import BaseModel


class TripCreate(BaseModel):
    destination: str
    budget: int
    days: int


class TripResponse(BaseModel):
    id: int
    destination: str
    budget: int
    days: int

    class Config:
        from_attributes = True