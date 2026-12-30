
from fastapi import FastAPI, HTTPException

from backend.app.api.tickets import router as tickets_router

from backend.app.db.database import engine, Base

# Import models so SQLAlchemy knows about the tables
from backend.app.models.ticket import Ticket  # noqa: F401


# Create database tables if they do not exist
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="ResolveAI",
    description="Intelligent IT Service Desk and Incident Management Platform",
    version="1.0.0"
)


# Register ticket management APIs
app.include_router(tickets_router)


@app.get("/")
def home():

    return {
        "message": "Welcome to ResolveAI",
        "status": "Backend is running"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "application": "ResolveAI"
    }


@app.get("/database-health")
def database_health():

    try:

        from sqlalchemy import text

        with engine.connect() as connection:

            connection.execute(text("SELECT 1"))

        return {
            "status": "connected",
            "database": "resolveai_db"
        }

    except Exception:

        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )
