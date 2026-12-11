import requests

url = "https://geocoding-api.open-meteo.com/v1/search"
params = {"name": "Nairobi", "count": 1}

response = requests.get(url, params=params)

print(response.status_code)
print(response.json())