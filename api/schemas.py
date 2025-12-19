from pydantic import BaseModel

# Defines the structure for the incoming API request from the user
class WeatherRequest(BaseModel):
    city: str

# Defines the structure for the API response sent back to the user
class WeatherResponse(BaseModel):
    city: str
    temperature: float
    description: str
    advice: list[str]