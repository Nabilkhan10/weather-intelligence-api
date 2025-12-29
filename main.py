"""
Weather Intelligence & Analytics API
A FastAPI-based backend service that aggregates weather data from Visual Crossing.
"""

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
from contextlib import asynccontextmanager

from app.config import settings
from app.middleware.rate_limit import RateLimitMiddleware
from app.routers import weather, health
from app.utils.logger import setup_logging

# Setup logging
setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup/shutdown events."""
    logger.info("Starting Weather Intelligence API...")
    logger.info(f"Environment: {settings.environment}")
    yield
    logger.info("Shutting down Weather Intelligence API...")


# Initialize FastAPI app
app = FastAPI(
    title="Weather Intelligence API",
    description="A backend service that aggregates real-time, historical, and forecast weather data",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rate limiting middleware
app.add_middleware(RateLimitMiddleware)

# Include routers
app.include_router(weather.router, prefix="/weather", tags=["weather"])
app.include_router(health.router, tags=["health"])


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler for unhandled errors."""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error. Please try again later."},
    )


@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "Weather Intelligence API",
        "version": "1.0.0",
        "status": "operational",
        "docs": "/docs",
    }
