from pydantic import BaseModel

# 定義前端輸入
class UserRequest(BaseModel):
    city: str
    gender: str | None = None

# 定義天氣資料格式 (給 A 同學看)
class WeatherData(BaseModel):
    city: str
    temperature: float
    description: str
    feels_like: float

# 定義最終建議格式 (給 B 同學看)
class OutfitRecommendation(BaseModel):
    city: str
    current_temp: float
    outfit: str
    advice: str