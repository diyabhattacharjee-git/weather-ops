"""
WeatherOps Backend
Entry point for the Flask application.
"""

import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

from routes.weather import weather_bp

# Load environment variables from .env file
load_dotenv()

def create_app():
    app = Flask(__name__)

    # Allow requests from the React frontend (any origin, for local dev)
    # In production, you'll restrict this to your actual frontend domain
    CORS(app)

    # Register our weather routes
    app.register_blueprint(weather_bp)

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug_mode = os.getenv("FLASK_ENV") == "development"
    app.run(host="0.0.0.0", port=port, debug=debug_mode)