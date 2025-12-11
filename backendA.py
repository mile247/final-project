# backendA.py

import os
import requests
from dotenv import load_dotenv

# Load API Key dari .env
load_dotenv()
API_KEY = os.getenv("API_KEY")

def get_weather(city_name: str):
    """
    Ambil data cuaca dari OpenWeatherMap untuk kota tertentu
    dan format agar siap dipakai Backend B.
    """
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&units=metric"
        data = requests.get(url).json()
        return {
            "temperature": data["main"]["temp"],
            "weather": data["weather"][0]["main"]
        }
    except:
        # kalau ada error (misal kota tidak valid), return None
        return {"temperature": None, "weather": None}
