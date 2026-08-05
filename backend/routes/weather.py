"""
Weather routes Blueprint.
Handles all /api/weather and /api/health endpoints.
"""

import os
import requests
from flask import Blueprint, jsonify, request

# Blueprint groups related routes together under one namespace
weather_bp = Blueprint("weather", __name__)

# Base URL for OpenWeatherMap's current weather endpoint
OPENWEATHER_BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


@weather_bp.route("/api/health", methods=["GET"])
def health_check():
    """
    Simple health check endpoint.
    DevOps tools (Docker, Render, load balancers) ping this
    to confirm the backend is alive.
    """
    return jsonify({"status": "OK"}), 200


@weather_bp.route("/api/weather", methods=["GET"])
def get_weather():
    """
    Fetch current weather for a given city.
    Example: GET /api/weather?city=Kolkata
    """
    city = request.args.get("city")

    #Input validation
    if not city or city.strip() == "":
        return jsonify({"error": "City parameter is required"}), 400

    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        # This is a SERVER misconfiguration, not a user error
        return jsonify({"error": "Server misconfiguration: API key missing"}), 500

    #Call OpenWeatherMap
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"  # Celsius instead of Kelvin
    }

    try:
        response = requests.get(OPENWEATHER_BASE_URL, params=params, timeout=10)
    except requests.exceptions.RequestException as e:
        # Network failure, timeout, DNS issue, etc.
        return jsonify({"error": f"Failed to reach weather service: {str(e)}"}), 503

    #Handle OpenWeatherMap's response
    if response.status_code == 404:
        return jsonify({"error": f"City '{city}' not found"}), 404

    if response.status_code == 401:
        return jsonify({"error": "Invalid or inactive API key"}), 401

    if response.status_code != 200:
        return jsonify({"error": "Unexpected error from weather service"}), response.status_code

    data = response.json()

    #Shape the response into exactly what the frontend needs
    result = {
        "city": data.get("name"),
        "country": data.get("sys", {}).get("country"),
        "temperature": data.get("main", {}).get("temp"),
        "humidity": data.get("main", {}).get("humidity"),
        "wind_speed": data.get("wind", {}).get("speed"),
        "condition": data.get("weather", [{}])[0].get("main"),
        "description": data.get("weather", [{}])[0].get("description"),
        "icon": data.get("weather", [{}])[0].get("icon"),
    }

    return jsonify(result), 200