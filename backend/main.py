from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class TripRequest(BaseModel):
    destination: str
    budget: int
    days: int
    interests: list[str]


@app.get("/")
def root():
    return {"message": "AI Travel Agent API is running!"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/trips")
def create_trip(trip: TripRequest):
    return {
        "message": "Trip received successfully",
        "trip": trip
    }