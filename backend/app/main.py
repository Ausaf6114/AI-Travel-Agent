from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import trips


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="AI Travel Agent API",
    description="Backend API for AI Travel Agent",
    version="1.0.0"
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Include routers
app.include_router(
    trips.router,
    prefix="/trips",
    tags=["Trips"]
)


# Root endpoint
@app.get("/")
def root():
    return {
        "message": "AI Travel Agent API is running"
    }


# Health check
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }