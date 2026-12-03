import requests

CITIES = {
    "서울": (37.57, 126.98),
    "부산": (35.18, 129.08),
    "대구": (35.87, 128.60),
    "인천": (37.46, 126.71),
    "광주": (35.16, 126.85),
    "대전": (36.35, 127.38),
    "울산": (35.54, 129.31),
    "전주": (35.82, 127.15),
    "제주": (33.50, 126.53),
}

WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
AIR_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"


def get_weather(lat, lon):
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,precipitation,precipitation_probability",
        "timezone": "Asia/Seoul",
    }
    response = requests.get(WEATHER_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    now = data["current"]
    return {
        "time": now["time"],
        "temp": now["temperature_2m"],
        "rain": now["precipitation"],
        "rain_prob": now["precipitation_probability"],
    }


def get_dust(lat, lon):
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "pm10,pm2_5",
        "timezone": "Asia/Seoul",
    }
    response = requests.get(AIR_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    now = data["current"]
    return {
        "pm10": now["pm10"],
        "pm25": now["pm2_5"],
    }
