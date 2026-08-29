from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database import Base


class Trip(Base):
    __tablename__ = "trips"

    id = Column(Integer, primary_key=True, index=True)

    destination = Column(String, nullable=False)
    budget = Column(Integer, nullable=False)
    days = Column(Integer, nullable=False)

    interests = Column(String, nullable=True)
    travel_style = Column(String, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )