from fastapi import FastAPI
import joblib
import numpy as np

app = FastAPI()

model = joblib.load("model.pkl")

@app.get("/")
def home():
    return {"message": "API running"}

@app.get("/predict")
def predict(area: float, bedrooms: int, bathrooms: int, distance_metro: float):

    data = np.array([[area, bedrooms, bathrooms, distance_metro]])
    price = model.predict(data)[0]

    return {"predicted_price": round(price, 2)}