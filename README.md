# 🌤 Weather Intelligence & Analytics API

A production-ready FastAPI-based backend service that aggregates real-time, historical, and forecast weather data from the Visual Crossing Timeline API. Features analytics, caching, rate limiting, and a clean REST API.

## ✨ Features

- **Current Weather & Forecast** - Get real-time weather and 7-day forecasts
- **Historical Data** - Query weather data for any date range
- **Weather Analytics** - Automatic calculation of averages, extremes, and insights
- **Intelligent Caching** - In-memory or Redis caching to reduce API calls
- **Rate Limiting** - Protect your API with configurable rate limits
- **Production Ready** - Logging, error handling, health checks, and more

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Visual Crossing API key ([Get one here](https://www.visualcrossing.com/weather-api))

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd weather-intelligence-api
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your Visual Crossing API key
   ```

5. **Run the server**
   ```bash
   uvicorn main:app --reload
   ```

6. **Access the API**
   - API: http://127.0.0.1:8000
   - Interactive Docs: http://127.0.0.1:8000/docs
   - Alternative Docs: http://127.0.0.1:8000/redoc

## 📚 API Endpoints

### Get Current Weather & Forecast
```http
GET /weather/{city}
```

**Example:**
```bash
curl http://127.0.0.1:8000/weather/chicago
```

**Response:**
```json
{
  "city": "Chicago, IL, USA",
  "current_temp": 5.2,
  "conditions": "Partly cloudy",
  "feels_like": 2.1,
  "humidity": 67,
  "wind_kph": 13,
  "forecast_days": [...]
}
```

### Get Historical Weather
```http
GET /weather/{city}/history?start=2024-01-01&end=2024-01-07
```

**Example:**
```bash
curl "http://127.0.0.1:8000/weather/london/history?start=2024-01-01&end=2024-01-07"
```

### Get Weather Summary & Analytics
```http
GET /weather/{city}/summary
```

**Example:**
```bash
curl http://127.0.0.1:8000/weather/chicago/summary
```

**Response:**
```json
{
  "city": "Chicago, IL, USA",
  "period_days": 15,
  "avg_temp": 6.3,
  "max_temp": 12.1,
  "min_temp": -3.2,
  "rain_days": 3,
  "avg_humidity": 65.5,
  "avg_wind_speed": 15.2
}
```

### Health Check
```http
GET /health
GET /health/detailed
```

## ⚙️ Configuration

All configuration is done via environment variables in `.env`:

| Variable | Description | Default |
|----------|-------------|---------|
| `VISUAL_CROSSING_KEY` | Your Visual Crossing API key | **Required** |
| `CACHE_TTL` | Cache time-to-live in seconds | 300 |
| `CACHE_TYPE` | Cache backend (`memory` or `redis`) | memory |
| `RATE_LIMIT_PER_MINUTE` | Requests per minute limit | 60 |
| `RATE_LIMIT_PER_HOUR` | Requests per hour limit | 1000 |
| `LOG_LEVEL` | Logging level | INFO |

### Using Redis Cache (Optional)

1. Install and run Redis:
   ```bash
   # Using Docker
   docker run -d -p 6379:6379 redis:alpine
   ```

2. Update `.env`:
   ```env
   CACHE_TYPE=redis
   REDIS_URL=redis://localhost:6379
   ```

## 🏗 Project Structure

```
weather-intelligence-api/
├── app/
│   ├── __init__.py
│   ├── config.py              # Configuration settings
│   ├── fetcher/
│   │   ├── __init__.py
│   │   └── visual_crossing.py  # Visual Crossing API client
│   ├── cache/
│   │   ├── __init__.py
│   │   ├── memory_cache.py     # In-memory cache
│   │   └── cache_manager.py    # Cache abstraction
│   ├── analyzer/
│   │   ├── __init__.py
│   │   └── weather_analyzer.py # Weather data analysis
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── weather.py          # Weather endpoints
│   │   └── health.py           # Health check endpoints
│   ├── middleware/
│   │   ├── __init__.py
│   │   └── rate_limit.py       # Rate limiting middleware
│   └── utils/
│       ├── __init__.py
│       └── logger.py           # Logging configuration
├── main.py                      # FastAPI application entry point
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🔒 Security Best Practices

- ✅ **Never commit your API key** - Use `.env` file (already in `.gitignore`)
- ✅ **Rotate your API key** if it was ever exposed
- ✅ **Use environment variables** for all sensitive data
- ✅ **Rate limiting** protects against abuse
- ✅ **CORS** configured (update `allow_origins` for production)

## 🧪 Testing

Test the API using the interactive docs at `/docs` or with curl:

```bash
# Current weather
curl http://127.0.0.1:8000/weather/chicago

# Historical data
curl "http://127.0.0.1:8000/weather/london/history?start=2024-01-01&end=2024-01-07"

# Summary
curl http://127.0.0.1:8000/weather/tokyo/summary

# Health check
curl http://127.0.0.1:8000/health
```

## 🚀 Deployment

### Docker (Coming Soon)

```bash
docker build -t weather-api .
docker run -p 8000:8000 --env-file .env weather-api
```

### Production Considerations

- Use a production ASGI server: `uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4`
- Set up proper logging (file-based or centralized)
- Use Redis for distributed caching
- Configure CORS for your frontend domain
- Set up monitoring and alerting
- Use environment-specific `.env` files

## 📊 Future Enhancements

- [ ] Unit and integration tests
- [ ] Docker containerization
- [ ] CI/CD pipeline (GitHub Actions)
- [ ] Web dashboard (React/Flask)
- [ ] Weather alerts and notifications
- [ ] Multi-city comparison
- [ ] Weather risk scoring
- [ ] Database for historical data storage

## 📝 License

MIT License - feel free to use this project for your portfolio!

## 🙏 Acknowledgments

- [Visual Crossing](https://www.visualcrossing.com/) for the weather API
- [FastAPI](https://fastapi.tiangolo.com/) for the amazing framework

---

**Built with ❤️ for backend engineers who want to showcase their API design skills.**

