import os
import requests
from datetime import datetime, timedelta

# ======================
# CONFIG
# ======================
API_KEY = os.getenv("WEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/forecast"

# ======================
# FETCH WEATHER DATA
# ======================
def get_weather_data(city: str):
    if not API_KEY:
        raise ValueError("ERROR: WEATHER_API_KEY is not set in the environment.")

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "zh_tw" # Get description in Traditional Chinese
    }
    response = requests.get(BASE_URL, params=params)
    response.raise_for_status()  # Raises an exception for 4XX or 5XX status codes
    return response.json()

# ======================
# RECOMMENDATION LOGIC
# ======================
def get_recommendation_logic(weather_data: dict):
    advice = []
    now = datetime.utcnow()
    five_hours_later = now + timedelta(hours=5)

    rain_soon = False
    windy = False
    current_temp = None
    description = "No forecast data available"

    if not weather_data.get("list"):
        return {
            "temperature": -1,
            "description": "City not found or data unavailable",
            "advice": ["Please check the city name and try again."]
        }
    
    # Set current temp and description from the first available forecast
    current_temp = weather_data["list"][0]["main"]["temp"]
    description = weather_data["list"][0]["weather"][0]["description"]

    for entry in weather_data["list"]:
        forecast_time = datetime.utcfromtimestamp(entry["dt"])

        # Only check weather conditions for the next 5 hours
        if forecast_time <= five_hours_later:
            # Rain check
            if "rain" in entry or entry["weather"][0]["main"] == "Rain":
                rain_soon = True

            # Wind check (>= 7 m/s is considered windy)
            if entry["wind"]["speed"] >= 7:
                windy = True

    # ======================
    # OUTFIT/ADVICE RULES
    # ======================
    if current_temp >= 28:
        advice.append("天氣炎熱，建議穿著輕便涼爽的衣物，如 T-shirt、短褲。")
    elif 22 <= current_temp < 28:
        advice.append("天氣舒適，建議穿著長袖上衣、長褲或薄外套。")
    elif 15 <= current_temp < 22:
        advice.append("天氣稍涼，建議加一件外套或毛衣。")
    else:
        advice.append("天氣寒冷，建議穿著厚外套、毛衣、圍巾等保暖衣物。")

    if rain_soon:
        advice.append("未來幾小時可能下雨，建議攜帶雨具。")

    if windy:
        advice.append("風較大，建議穿著防風外套。")

    return {
        "temperature": current_temp,
        "description": description,
        "advice": advice
    }
