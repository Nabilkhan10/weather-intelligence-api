"""Health check endpoints."""

from fastapi import APIRouter
import logging

from app.cache.cache_manager import cache_manager
from app.fetcher.visual_crossing import VisualCrossingFetcher

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/health")
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        API health status
    """
    return {
        "status": "healthy",
        "service": "Weather Intelligence API",
        "version": "1.0.0"
    }


@router.get("/health/detailed")
async def detailed_health_check():
    """
    Detailed health check with component status.
    
    Returns:
        Detailed health status including cache and API connectivity
    """
    health_status = {
        "status": "healthy",
        "service": "Weather Intelligence API",
        "version": "1.0.0",
        "components": {
            "cache": "operational",
            "api": "unknown"
        }
    }
    
    # Test cache
    try:
        test_key = "__health_check__"
        cache_manager.set(test_key, "test", ttl=1)
        value = cache_manager.get(test_key)
        if value == "test":
            health_status["components"]["cache"] = "operational"
        else:
            health_status["components"]["cache"] = "degraded"
        cache_manager.delete(test_key)
    except Exception as e:
        logger.error(f"Cache health check failed: {e}")
        health_status["components"]["cache"] = "unavailable"
        health_status["status"] = "degraded"
    
    # Test API connectivity (lightweight test)
    try:
        fetcher = VisualCrossingFetcher()
        # We don't actually make a request here to avoid rate limits
        # Just check if the fetcher is properly initialized
        if fetcher.api_key and fetcher.base_url:
            health_status["components"]["api"] = "configured"
    except Exception as e:
        logger.error(f"API health check failed: {e}")
        health_status["components"]["api"] = "misconfigured"
        health_status["status"] = "degraded"
    
    return health_status

