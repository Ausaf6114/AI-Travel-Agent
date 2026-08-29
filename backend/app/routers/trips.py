from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Trip
from app.schemas import TripCreate, TripResponse
from app.services.itinerary_service import generate_itinerary

router = APIRouter(
    prefix="/trips",
    tags=["Trips"]
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=TripResponse)
def create_trip(
    trip_data: TripCreate,
    db: Session = Depends(get_db)
):
    trip = Trip(
        destination=trip_data.destination,
        budget=trip_data.budget,
        days=trip_data.days,
        interests=trip_data.interests,
        travel_style=trip_data.travel_style
    )

    db.add(trip)
    db.commit()
    db.refresh(trip)

    return trip


@router.get("/", response_model=list[TripResponse])
def get_trips(
    db: Session = Depends(get_db)
):
    return db.query(Trip).all()



@router.post("/{trip_id}/itinerary")
def create_itinerary(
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

    itinerary = generate_itinerary(
        destination=trip.destination,
        budget=trip.budget,
        days=trip.days,
        interests=trip.interests,
        travel_style=trip.travel_style
    )

    return {
        "trip_id": trip.id,
        "destination": trip.destination,
        "itinerary": itinerary
    }


@router.get("/{trip_id}", response_model=TripResponse)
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


@router.patch("/{trip_id}", response_model=TripResponse)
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
    trip.interests = trip_data.interests
    trip.travel_style = trip_data.travel_style

    db.commit()
    db.refresh(trip)

    return trip


@router.delete("/{trip_id}")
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