"""Visual Crossing API integration."""

import requests
import logging
from typing import Dict, Any, Optional
from datetime import datetime, date
from app.config import settings

logger = logging.getLogger(__name__)


class VisualCrossingFetcher:
    """Fetches weather data from Visual Crossing Timeline API."""
    
    def __init__(self):
        self.base_url = settings.visual_crossing_base_url
        self.api_key = settings.visual_crossing_key
    
    def get_weather(
        self,
        location: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        unit_group: str = "metric"
    ) -> Dict[str, Any]:
        """
        Fetch weather data for a location.
        
        Args:
            location: City name or coordinates (e.g., "chicago", "41.881832,-87.623177")
            start_date: Start date for historical data (YYYY-MM-DD)
            end_date: End date for historical data (YYYY-MM-DD)
            unit_group: Unit system ("metric", "us", "uk")
        
        Returns:
            Dictionary containing weather data from Visual Crossing API
        
        Raises:
            requests.RequestException: If API request fails
        """
        url = f"{self.base_url}/{location}"
        
        params = {
            "unitGroup": unit_group,
            "key": self.api_key,
            "contentType": "json"
        }
        
        # Add date range for historical data
        if start_date:
            params["start"] = start_date
        if end_date:
            params["end"] = end_date
        
        try:
            logger.info(f"Fetching weather data for location: {location}")
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            
            if "days" not in data:
                logger.warning(f"Unexpected response structure for {location}")
                raise ValueError("Invalid response from Visual Crossing API")
            
            logger.info(f"Successfully fetched weather data for {location}")
            return data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching weather data for {location}: {e}")
            raise
    
    def get_current_weather(self, location: str) -> Dict[str, Any]:
        """Get current weather and forecast for a location."""
        return self.get_weather(location)
    
    def get_historical_weather(
        self,
        location: str,
        start_date: str,
        end_date: str
    ) -> Dict[str, Any]:
        """Get historical weather data for a date range."""
        return self.get_weather(location, start_date=start_date, end_date=end_date)

