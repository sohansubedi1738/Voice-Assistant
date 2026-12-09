import requests
def get_weather(city):
    response = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json")
    data = response.json()
    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]
    
    weather_response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m&hourly=precipitation_probability&forecast_hours=1&timezone=auto")
    weather_data = weather_response.json()

    temperature = weather_data["current"]["temperature_2m"]
    wind_speed = weather_data["current"]["wind_speed_10m"]
    rain_probability = weather_data["hourly"]["precipitation_probability"][0]
    return temperature, wind_speed, rain_probability
