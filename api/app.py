from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import pickle
import numpy as np
from pathlib import Path

from services.recommendation_service import recommend_restaurants
from services.location_analytics_service import get_city_analytics

# ==================================================
# Base Directory
# ==================================================
BASE_DIR = Path(__file__).parent.parent

# ==================================================
# Create FastAPI app
# ==================================================
app = FastAPI(title="Restaurant Intelligence API")

# ==================================================
# ENABLE CORS (REQUIRED FOR HTML/JS FRONTEND)
# ==================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==================================================
# Load trained models and scaler
# ==================================================
with open(BASE_DIR / "models" / "rating_model.pkl", "rb") as f:
    rating_model = pickle.load(f)

with open(BASE_DIR / "models" / "scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

with open(BASE_DIR / "models" / "cuisine_model.pkl", "rb") as f:
    cuisine_model = pickle.load(f)

# ==================================================
# Root endpoint
# ==================================================
@app.get("/")
def home():
    return {
        "message": "Restaurant Intelligence API is running",
        "endpoints": [
            "/predict-rating",
            "/recommend",
            "/classify-cuisine",
            "/location-analytics",
        ],
    }

# ==================================================
# TASK 1: RATING PREDICTION API
# ==================================================
@app.post("/predict-rating")
def predict_rating(
    average_cost_for_two: float,
    votes: int,
    price_range: int,
    city: int,
):
    """
    Predict restaurant rating
    """

    input_data = np.array(
        [[average_cost_for_two, votes, price_range, city]]
    )

    scaled_data = scaler.transform(input_data)
    prediction = rating_model.predict(scaled_data)

    return {
        "predicted_rating": round(float(prediction[0]), 2)
    }

# ==================================================
# TASK 2: RECOMMENDATION SYSTEM API
# ==================================================
@app.post("/recommend")
def recommend(
    city: str,
    cuisine: str,
    max_cost: float,
    min_rating: float = 3.0,
    top_n: int = 5,
):
    """
    Recommend restaurants based on user preferences
    """

    recommendations = recommend_restaurants(
        city=city,
        cuisine=cuisine,
        max_cost=max_cost,
        min_rating=min_rating,
        top_n=top_n,
    )

    if not recommendations:
        return {
            "message": "No restaurants found for given preferences",
            "recommendations": [],
        }

    return {
        "total_recommendations": len(recommendations),
        "recommendations": recommendations,
    }

# ==================================================
# TASK 3: CUISINE CLASSIFICATION API (WORKING VERSION)
# ==================================================
@app.post("/classify-cuisine")
def classify_cuisine(
    average_cost_for_two: float,
    votes: int,
    city: int,
    price_range: int,
):
    """
    Predict primary cuisine
    """

    input_data = np.array(
        [[average_cost_for_two, votes, city, price_range]]
    )

    scaled_input = scaler.transform(input_data)

    predicted_cuisine = cuisine_model.predict(scaled_input)[0]

    return {
        "predicted_cuisine": predicted_cuisine
    }

# ==================================================
# TASK 4: LOCATION-BASED ANALYTICS API
# ==================================================
@app.get("/location-analytics")
def location_analytics(top_n: int = 10):
    """
    City-wise restaurant analytics
    """

    analytics = get_city_analytics(top_n=top_n)

    return {
        "total_cities": len(analytics),
        "analytics": analytics,
    }

