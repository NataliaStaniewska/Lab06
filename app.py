from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sklearn.linear_model import LinearRegression
import numpy as np
import os

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello"}



# DODANIE MODELU

# dane treningowe
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([2, 4, 6, 8, 10])

# trenowanie modelu
model = LinearRegression()
model.fit(X, y)

# model danych wejściowych do endpointu
class InputData(BaseModel):
    x: float

@app.post("/predict")
def predict(data: InputData):
    prediction = model.predict([[data.x]])
    return {
        "x": data.x,
        "prediction": float(prediction[0])
    }


@app.get("/info")
def info():
    return {
        "model_type": "LinearRegression",
        "number_of_features": 1,
        "training_samples": len(X),
        "model_version": os.getenv("MODEL_VERSION", "brak")
    }

@app.get("/health")
def health():
    return {"status": "ok"}
