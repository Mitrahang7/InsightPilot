
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import datasets
from app.core.database import initialize_database


@asynccontextmanager
async def lifespan(app: FastAPI):

    initialize_database()

    yield


app = FastAPI(
    title="InsightPilot API",
    description="Backend API for the InsightPilot Autonomous Data Analyst",
    version="1.0.0",
    lifespan=lifespan
)


app.include_router(datasets.router)


@app.get("/")
def root():

    return {
        "message": "Welcome to InsightPilot API",
        "status": "running"
    }


@app.get("/api/health")
def health_check():

    return {
        "status": "healthy",
        "application": "InsightPilot"
    }
