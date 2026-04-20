import numpy as np
import joblib

model = joblib.load("new_model.pkl")

def predict_price(area, bedrooms, age):
    data = np.array([[area, bedrooms, age]])
    predictions = model.predict(data)
    return float(predictions[0])