import os
import json
import requests
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

app = Flask(__name__)
load_dotenv()

API_KEY = os.getenv("WEATHERSTACK_API_KEY")


with open("weather_gifs.json", "r") as file:
    weather_mapping = json.load(file)


gif_paths = {
    "sunny": "gifs/sunny1.gif",
    "cloudy": "gifs/cloudy.gif",
    "rainy": "gifs/rain.gif",
    "thunder": "gifs/thunder.gif",
    "snowy": "gifs/snow.gif",
    "default": "gifs/clear_sky.gif",
    "fog":"gifs/mist.gif",
    "windy": "gifs/windy.gif"
}


def get_gif_for_condition(description):
    """Match weather description with a corresponding GIF"""
    description = description.lower()
    for key, keywords in weather_mapping.items():
        if any(word in description for word in keywords):
            return gif_paths.get(key, gif_paths["default"])
    return gif_paths["default"]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/get_weather", methods=["POST"])
def get_weather():
    data = request.get_json()
    city = data.get("city", "").strip()

    if not city:
        return jsonify({"error": "City name is required"}), 400

    
    url = f"http://api.weatherstack.com/current?access_key={API_KEY}&query={city}"
    response = requests.get(url)

    if response.status_code != 200:
        return jsonify({"error": "Failed to connect to WeatherStack API"}), 500

    weather_data = response.json()
    if "error" in weather_data:
        return jsonify({"error": "City not found"}), 404

    current = weather_data["current"]
    location = weather_data["location"]
    description = current["weather_descriptions"][0]

    gif_path = get_gif_for_condition(description)

    result = {
        "city": location["name"],
        "country": location["country"],
        "temperature": current["temperature"],
        "feels_like": current["feelslike"],
        "humidity": current["humidity"],
        "pressure": current["pressure"],
        "wind_speed": current["wind_speed"],
        "description": description,
        "gif_path": gif_path
    }

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
