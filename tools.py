import requests


def get_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,precipitation"
    }

    response = requests.get(url, params=params, timeout=10)

    if response.status_code != 200:
        return {"error": "Weather service failed", "status": response.status_code}

    current = response.json()["current"]
    return {
        "temperature_c": current["temperature_2m"],
        "rain_mm": current["precipitation"]
    }


if __name__ == "__main__":
    print("Mumbai:", get_weather(19.076, 72.8777))
    print("Delhi:", get_weather(28.6, 77.2))