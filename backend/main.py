from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import engine, SessionLocal, Base
from models import Trip
from schemas import TripCreate, TripResponse


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Travel Agent API",
    version="0.1.0"
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {
        "message": "AI Travel Agent API is running!"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post(
    "/trips",
    response_model=TripResponse
)
def create_trip(
    trip_data: TripCreate,
    db: Session = Depends(get_db)
):
    trip = Trip(
        destination=trip_data.destination,
        budget=trip_data.budget,
        days=trip_data.days
    )

    db.add(trip)
    db.commit()
    db.refresh(trip)

    return trip


@app.get(
    "/trips",
    response_model=list[TripResponse]
)
def get_trips(
    db: Session = Depends(get_db)
):
    return db.query(Trip).all()


@app.get(
    "/trips/{trip_id}",
    response_model=TripResponse
)
def get_trip(
    trip_id: int,
    db: Session = Depends(get_db)
):
    trip = (
        db.query(Trip)
        .filter(Trip.id == trip_id)
        .first()
    )

    if not trip:
        raise HTTPException(
            status_code=404,
            detail="Trip not found"
        )

    return trip


@app.patch(
    "/trips/{trip_id}",
    response_model=TripResponse
)
def update_trip(
    trip_id: int,
    trip_data: TripCreate,
    db: Session = Depends(get_db)
):
    trip = (
        db.query(Trip)
        .filter(Trip.id == trip_id)
        .first()
    )

    if not trip:
        raise HTTPException(
            status_code=404,
            detail="Trip not found"
        )

    trip.destination = trip_data.destination
    trip.budget = trip_data.budget
    trip.days = trip_data.days

    db.commit()
    db.refresh(trip)

    return trip


@app.delete("/trips/{trip_id}")
def delete_trip(
    trip_id: int,
    db: Session = Depends(get_db)
):
    trip = (
        db.query(Trip)
        .filter(Trip.id == trip_id)
        .first()
    )

    if not trip:
        raise HTTPException(
            status_code=404,
            detail="Trip not found"
        )

    db.delete(trip)
    db.commit()

    return {
        "message": "Trip deleted successfully"
    }