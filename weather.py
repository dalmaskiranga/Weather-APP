import requests

city = input("Enter a city name: ")

# Step 1: city name -> coordinates
geo_url = "https://geocoding-api.open-meteo.com/v1/search"
geo_params = {"name": city, "count": 1}

try:
    geo_response = requests.get(geo_url, params=geo_params, timeout=10)
    geo_response.raise_for_status()
except requests.RequestException:
    print("Error: could not reach the geocoding service. Check your internet.")
    exit(1)

geo_data = geo_response.json()

if "results" not in geo_data:
    print(f"Error: no city found matching '{city}'.")
    exit(1)

place = geo_data["results"][0]
lat = place["latitude"]
lon = place["longitude"]

# Step 2: coordinates -> current weather
weather_url = "https://api.open-meteo.com/v1/forecast"
weather_params = {
    "latitude": lat,
    "longitude": lon,
    "current": "temperature_2m,wind_speed_10m",
}

try:
    weather_response = requests.get(weather_url, params=weather_params, timeout=10)
    weather_response.raise_for_status()
except requests.RequestException:
    print("Error: could not reach the weather service. Check your internet.")
    exit(1)

weather_data = weather_response.json()

current = weather_data["current"]
units = weather_data["current_units"]

temp = current["temperature_2m"]
wind = current["wind_speed_10m"]

print()
print(f"Weather in {place['name']}, {place['country']}")
print(f"Temperature: {temp}{units['temperature_2m']}")
print(f"Wind speed: {wind} {units['wind_speed_10m']}")