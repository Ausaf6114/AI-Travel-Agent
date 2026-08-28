from fastapi import FastAPI

from app.database import engine, Base
from app.routers.trips import router as trips_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="AI Travel Agent API",
    version="0.1.0"
)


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


app.include_router(trips_router)