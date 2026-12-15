from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# Create FastAPI application
app = FastAPI(title="California Housing Price Prediction API")

# Load trained ML model
model = joblib.load("house_price_prediction.pkl")


# Define input features
class HouseDetails(BaseModel):
    MedInc: float
    HouseAge: float
    AveRooms: float
    AveBedrms: float
    Population: float
    AveOccup: float
    Latitude: float
    Longitude: float


# Home route
@app.get("/")
def home():
    return {
        "message": "California Housing Price Prediction API is running!"
    }


# Prediction route
@app.post("/predict")
def predict_price(data: HouseDetails):

    input_data = pd.DataFrame([{
        "MedInc": data.MedInc,
        "HouseAge": data.HouseAge,
        "AveRooms": data.AveRooms,
        "AveBedrms": data.AveBedrms,
        "Population": data.Population,
        "AveOccup": data.AveOccup,
        "Latitude": data.Latitude,
        "Longitude": data.Longitude
    }])

    prediction = model.predict(input_data)

    return {
        "predicted_price": round(float(prediction[0]), 4)
    }