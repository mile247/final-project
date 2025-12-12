# main.py

from fastapi import FastAPI
from pydantic import BaseModel
from backendA import get_weather  # pastikan backendA.py sudah ada

app = FastAPI(title="Weather Backend A API")

# Model input
class WeatherRequest(BaseModel):
    city: str

# Model output
class WeatherResponse(BaseModel):
    temperature: float
    weather: str

# Endpoint, Get weather information instead http post method
@app.get("/weather", response_model=WeatherResponse)
def weather_endpoint(request: WeatherRequest):
    data = get_weather(request.city)
    return WeatherResponse(
        temperature=data["temperature"],
        weather=data["weather"]
    )

# healthy route for webstie checking 
@app.get("/")
def read_root():
    return {"message": "website healthy"}

# because uvicorn start at 8000 port, but zeabur port use port 8080 forcely
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
