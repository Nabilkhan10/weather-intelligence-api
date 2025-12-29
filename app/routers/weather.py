"""Weather API endpoints."""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional
import logging

from app.fetcher.visual_crossing import VisualCrossingFetcher
from app.analyzer.weather_analyzer import WeatherAnalyzer
from app.cache.cache_manager import cache_manager

logger = logging.getLogger(__name__)

router = APIRouter()
fetcher = VisualCrossingFetcher()
analyzer = WeatherAnalyzer()


@router.get("/{city}")
async def get_weather(city: str):
    """
    Get current weather and forecast for a city.
    
    Args:
        city: City name or coordinates (e.g., "chicago", "london", "41.881832,-87.623177")
    
    Returns:
        Current weather and forecast data
    """
    cache_key = f"weather:{city}"
    
    # Check cache first
    cached_data = cache_manager.get(cache_key)
    if cached_data:
        logger.info(f"Returning cached data for {city}")
        return cached_data
    
    try:
        # Fetch from API
        weather_data = fetcher.get_current_weather(city)
        formatted_data = analyzer.format_current_weather(weather_data)
        
        # Cache the result
        cache_manager.set(cache_key, formatted_data)
        
        return formatted_data
        
    except ValueError as e:
        logger.error(f"Invalid response for {city}: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error fetching weather for {city}: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to fetch weather data: {str(e)}")


@router.get("/{city}/history")
async def get_historical_weather(
    city: str,
    start: str = Query(..., description="Start date (YYYY-MM-DD)"),
    end: str = Query(..., description="End date (YYYY-MM-DD)")
):
    """
    Get historical weather data for a city within a date range.
    
    Args:
        city: City name or coordinates
        start: Start date in YYYY-MM-DD format
        end: End date in YYYY-MM-DD format
    
    Returns:
        Historical weather data
    """
    cache_key = f"weather:history:{city}:{start}:{end}"
    
    # Check cache first
    cached_data = cache_manager.get(cache_key)
    if cached_data:
        logger.info(f"Returning cached historical data for {city}")
        return cached_data
    
    try:
        # Validate date format
        from datetime import datetime
        datetime.strptime(start, "%Y-%m-%d")
        datetime.strptime(end, "%Y-%m-%d")
        
        # Fetch from API
        weather_data = fetcher.get_historical_weather(city, start, end)
        
        # Format response
        response = {
            "city": weather_data.get("resolvedAddress", city),
            "start_date": start,
            "end_date": end,
            "days": weather_data.get("days", [])
        }
        
        # Cache the result (longer TTL for historical data)
        cache_manager.set(cache_key, response, ttl=3600)  # 1 hour
        
        return response
        
    except ValueError as e:
        logger.error(f"Invalid date format or response for {city}: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error fetching historical weather for {city}: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to fetch historical weather: {str(e)}")


@router.get("/{city}/summary")
async def get_weather_summary(city: str):
    """
    Get weather summary and insights for a city.
    
    Calculates averages, extremes, and other statistics from recent weather data.
    
    Args:
        city: City name or coordinates
    
    Returns:
        Weather summary with statistics and insights
    """
    cache_key = f"weather:summary:{city}"
    
    # Check cache first
    cached_data = cache_manager.get(cache_key)
    if cached_data:
        logger.info(f"Returning cached summary for {city}")
        return cached_data
    
    try:
        # Fetch weather data (defaults to current + forecast)
        weather_data = fetcher.get_current_weather(city)
        summary = analyzer.calculate_summary(weather_data)
        
        # Add city info
        summary["city"] = weather_data.get("resolvedAddress", city)
        summary["timezone"] = weather_data.get("timezone")
        
        # Cache the result
        cache_manager.set(cache_key, summary)
        
        return summary
        
    except ValueError as e:
        logger.error(f"Invalid response for {city}: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error generating summary for {city}: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to generate weather summary: {str(e)}")

