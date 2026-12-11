import requests

url = "https://geocoding-api.open-meteo.com/v1/search"
params = {"name": "Nairobi", "count": 1}

response = requests.get(url, params=params)

data = response.json()
place = data["results"][0]
print("Name:", place["name"])
print("Country:", place["country"])
print("Latitude:", place["latitude"])
print("Longitude:", place["longitude"])
