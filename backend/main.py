from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.routers.trips import router as trips_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="AI Travel Agent API",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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