# 🚀 Quick Start Guide

## Step 1: Install Dependencies

```bash
python -m venv venv
venv\Scripts\activate  # On Windows
pip install -r requirements.txt
```

## Step 2: Set Up Environment Variables

1. Copy the example environment file:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` and add your Visual Crossing API key:
   ```
   VISUAL_CROSSING_KEY=your_actual_api_key_here
   ```

## Step 3: Run the Server

```bash
uvicorn main:app --reload
```

The API will be available at:
- **API**: http://127.0.0.1:8000
- **Interactive Docs**: http://127.0.0.1:8000/docs
- **Alternative Docs**: http://127.0.0.1:8000/redoc

## Step 4: Test the API

### Using the Interactive Docs
Visit http://127.0.0.1:8000/docs and try the endpoints directly in your browser!

### Using curl (PowerShell)
```powershell
# Current weather
curl http://127.0.0.1:8000/weather/chicago

# Historical data
curl "http://127.0.0.1:8000/weather/london/history?start=2024-01-01&end=2024-01-07"

# Weather summary
curl http://127.0.0.1:8000/weather/tokyo/summary

# Health check
curl http://127.0.0.1:8000/health
```

## 🎯 Example Responses

### Current Weather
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

### Weather Summary
```json
{
  "city": "Chicago, IL, USA",
  "period_days": 15,
  "avg_temp": 6.3,
  "max_temp": 12.1,
  "min_temp": -3.2,
  "rain_days": 3,
  "avg_humidity": 65.5
}
```

## ⚠️ Important Notes

- **Never commit your `.env` file** - it's already in `.gitignore`
- If you exposed your API key, **regenerate it** at Visual Crossing
- The API uses caching to reduce calls to Visual Crossing
- Rate limiting is enabled (60 requests/minute, 1000/hour by default)

## 🐛 Troubleshooting

### "Module not found" error
Make sure you're in the project directory and have activated your virtual environment.

### "VISUAL_CROSSING_KEY not found" error
Check that your `.env` file exists and contains `VISUAL_CROSSING_KEY=your_key_here`

### API returns 500 error
Check the console logs for detailed error messages. Verify your API key is valid.

## 📚 Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the interactive API docs at `/docs`
- Customize rate limits and cache settings in `.env`
- Consider adding Redis for distributed caching

