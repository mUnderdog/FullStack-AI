# from fastapi import FastAPI
# import numpy as np
# import joblib

# app = FastAPI()

# # @app.get("/")
# # def home():
# #     return {"message": "ML API is working"}

# # # @app.get("/square/{number}")
# # # def square(number: int):
# # #     return {"number": number, "square": number*number}

# # # @app.get("/cube/{number}")
# # # def cube(number: int):
# # #     return {"number is ": number, "It's cube is ": number*number*number}

# model = joblib.load("model.pkl")

# # # @app.get("/predict/{value}")
# # # def predict(value: float):
# # #     prediction = model.predict(np.array([[value]]))
# # #     return {"input": value, "prediction": float(prediction[0])}

# from pydantic import BaseModel

# class InputData(BaseModel):
#     value: float

# @app.post("/predict")
# def predict(data: InputData):
#     prediction = model.predict(np.array([[data.value]]))
#     return {"prediction": float(prediction[0])}

from fastapi import FastAPI
from schemas import HouseInput
from utils import predict_price

app = FastAPI()

@app.get("/")
def home():
    return {"message": "House Price Prediction API"}

@app.post("/predict")
def predict(data: HouseInput):
    try: 
        result = predict_price(data.area, data.bedrooms, data.age)
        return {"predicted price": result}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))