from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    weather = None
    error = None

    if request.method == "POST":
        city = request.form.get("city")
        units = request.form.get("units")

        # Set units based on dropdown
        if units == "imperial":
            temp_unit = "fahrenheit"
            wind_unit = "mph"
        else:
            temp_unit = "celsius"
            wind_unit = "kmh"

        # Step 1: Geocoding
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {"name": city, "count": 1}

        try:
            geo_resp = requests.get(geo_url, params=geo_params, timeout=10)
            geo_data = geo_resp.json()

            if "results" not in geo_data:
                error = f"Could not find a city named '{city}'."
            else:
                place = geo_data["results"][0]
                lat = place["latitude"]
                lon = place["longitude"]

                # Step 2: Weather
                weather_url = "https://api.open-meteo.com/v1/forecast"
                weather_params = {
                    "latitude": lat,
                    "longitude": lon,
                    "current": "temperature_2m,wind_speed_10m",
                    "temperature_unit": temp_unit,
                    "wind_speed_unit": wind_unit,
                }

                weather_resp = requests.get(weather_url, params=weather_params, timeout=10)
                w_data = weather_resp.json()
                
                current = w_data["current"]
                w_units = w_data["current_units"]

                # Prepare data to send to the HTML
                weather = {
                    "city": f"{place['name']}, {place['country']}",
                    "temp": f"{current['temperature_2m']}{w_units['temperature_2m']}",
                    "wind": f"{current['wind_speed_10m']} {wind_unit}"
                }

        except requests.RequestException:
            error = "Network error. Could not reach the weather service."

    # Send data back to index.html
    return render_template("index.html", weather=weather, error=error)

if __name__ == "__main__":
    app.run(debug=True)