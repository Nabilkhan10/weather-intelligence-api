"""Weather data analysis and insights."""

import logging
from typing import Dict, Any, List
from datetime import datetime

logger = logging.getLogger(__name__)


class WeatherAnalyzer:
    """Analyzes weather data to generate insights and summaries."""
    
    @staticmethod
    def calculate_summary(weather_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate summary statistics from weather data.
        
        Args:
            weather_data: Weather data from Visual Crossing API
        
        Returns:
            Dictionary with summary statistics
        """
        if "days" not in weather_data or not weather_data["days"]:
            return {}
        
        days = weather_data["days"]
        
        # Extract temperatures
        temps = [day.get("temp") for day in days if day.get("temp") is not None]
        feels_like = [day.get("feelslike") for day in days if day.get("feelslike") is not None]
        
        # Extract precipitation
        precipitations = [day.get("precip") or 0 for day in days]
        
        # Extract humidity
        humidities = [day.get("humidity") for day in days if day.get("humidity") is not None]
        
        # Extract wind speeds
        wind_speeds = [day.get("windspeed") for day in days if day.get("windspeed") is not None]
        
        # Count rainy days (precipitation > 0)
        rain_days = sum(1 for p in precipitations if p > 0)
        
        # Calculate statistics
        summary = {
            "period_days": len(days),
            "avg_temp": round(sum(temps) / len(temps), 2) if temps else None,
            "max_temp": max(temps) if temps else None,
            "min_temp": min(temps) if temps else None,
            "avg_feels_like": round(sum(feels_like) / len(feels_like), 2) if feels_like else None,
            "total_precipitation": round(sum(precipitations), 2),
            "avg_precipitation": round(sum(precipitations) / len(precipitations), 2) if precipitations else 0,
            "rain_days": rain_days,
            "avg_humidity": round(sum(humidities) / len(humidities), 2) if humidities else None,
            "avg_wind_speed": round(sum(wind_speeds) / len(wind_speeds), 2) if wind_speeds else None,
            "max_wind_speed": max(wind_speeds) if wind_speeds else None,
        }
        
        # Add current conditions if available
        if days:
            today = days[0]
            summary["current_conditions"] = {
                "temp": today.get("temp"),
                "feels_like": today.get("feelslike"),
                "conditions": today.get("conditions"),
                "humidity": today.get("humidity"),
                "wind_speed": today.get("windspeed"),
                "pressure": today.get("pressure"),
                "uv_index": today.get("uvindex"),
            }
        
        return summary
    
    @staticmethod
    def extract_forecast(weather_data: Dict[str, Any], days: int = 7) -> List[Dict[str, Any]]:
        """
        Extract forecast data for specified number of days.
        
        Args:
            weather_data: Weather data from Visual Crossing API
            days: Number of forecast days to return
        
        Returns:
            List of forecast day dictionaries
        """
        if "days" not in weather_data:
            return []
        
        forecast = []
        for day in weather_data["days"][:days]:
            forecast.append({
                "date": day.get("datetime"),
                "temp_max": day.get("tempmax"),
                "temp_min": day.get("tempmin"),
                "temp": day.get("temp"),
                "conditions": day.get("conditions"),
                "precipitation": day.get("precip") or 0,
                "humidity": day.get("humidity"),
                "wind_speed": day.get("windspeed"),
                "description": day.get("description"),
            })
        
        return forecast
    
    @staticmethod
    def format_current_weather(weather_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Format current weather data for API response.
        
        Args:
            weather_data: Weather data from Visual Crossing API
        
        Returns:
            Formatted current weather dictionary
        """
        if "days" not in weather_data or not weather_data["days"]:
            return {}
        
        today = weather_data["days"][0]
        
        return {
            "city": weather_data.get("resolvedAddress", weather_data.get("address", "Unknown")),
            "timezone": weather_data.get("timezone"),
            "current_temp": today.get("temp"),
            "conditions": today.get("conditions"),
            "feels_like": today.get("feelslike"),
            "humidity": today.get("humidity"),
            "wind_kph": today.get("windspeed"),
            "wind_direction": today.get("winddir"),
            "pressure": today.get("pressure"),
            "uv_index": today.get("uvindex"),
            "visibility": today.get("visibility"),
            "description": today.get("description"),
            "forecast_days": WeatherAnalyzer.extract_forecast(weather_data, days=7)
        }

