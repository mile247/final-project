from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from api.schemas import WeatherRequest, WeatherResponse
from api.logic import get_weather_data, get_recommendation_logic
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = FastAPI(
    title="Weather Outfit Recommendation API",
    description="An API that provides outfit recommendations based on the weather forecast.",
    version="1.0.0"
)

# ==================
# CORS Middleware
# ==================
# This allows the frontend (running on a different port/domain) to communicate with the backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for simplicity. For production, you should restrict this.
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)

# ==================
# Static Files and Templates
# ==================
# Mount the 'static' directory to serve frontend files (CSS, JS, images)
app.mount("/static", StaticFiles(directory="static"), name="static")
# Use Jinja2 to render the main HTML page
templates = Jinja2Templates(directory="static")

# ==================
# API Endpoints
# ==================
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """
    Serves the main frontend page (index.html).
    """
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/recommendation", response_model=WeatherResponse)
async def get_recommendation_endpoint(request: WeatherRequest):
    """
    This is the core endpoint that receives a city name, fetches weather data,
    analyzes it, and returns a clothing recommendation.
    """
    try:
        # 1. Get weather data from the external API
        weather_data = get_weather_data(request.city)
        
        # 2. Process the data and get our recommendation
        recommendation = get_recommendation_logic(weather_data)
        
        # 3. Format the response using the WeatherResponse schema
        return WeatherResponse(
            city=request.city,
            temperature=recommendation["temperature"],
            description=recommendation["description"],
            advice=recommendation["advice"]
        )
    except requests.exceptions.HTTPError as e:
        # Handle errors from the external weather API (e.g., city not found)
        if e.response.status_code == 404:
            raise HTTPException(status_code=404, detail=f"City '{request.city}' not found.")
        else:
            raise HTTPException(status_code=500, detail=f"External weather API error: {e}")
    except ValueError as e:
        # Handle missing API key error
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        # Handle other unexpected errors
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {e}")

