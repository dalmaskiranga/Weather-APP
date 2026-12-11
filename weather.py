import requests

# Step 1: city name -> coordinates
geo_url = "https://geocoding-api.open-meteo.com/v1/search"
geo_params = {"name": "Nairobi", "count": 1}

geo_response = requests.get(geo_url, params=geo_params)
geo_data = geo_response.json()

place = geo_data["results"][0]
lat = place["latitude"]
lon = place["longitude"]

print("Name:", place["name"])
print("Country:", place["country"])
print("Latitude:", lat)
print("Longitude:", lon)

# Step 2: coordinates -> current weather
weather_url = "https://api.open-meteo.com/v1/forecast"
weather_params = {
    "latitude": lat,
    "longitude": lon,
    "current": "temperature_2m,wind_speed_10m",
}

weather_response = requests.get(weather_url, params=weather_params)
weather_data = weather_response.json()

print(weather_data)