import joblib
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
ap=FastAPI()
from pydantic import BaseModel

model=joblib.load("model.pkl")

ap.add_midleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:8000"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class user_data(BaseModel):
    age: int
    sex: str
    cp: int
    tresbp: int
    chol: int
    fbs: int
    restecg: int
    thalach: int
    exang: int
    oldpeak: float
    slope: int
    ca: int
    thal: int

@ap.post("/predict")
def predict(data: user_data):
    prediction=model.predict([[data.age,data.sex,data.cp,data.tresbps,data.chol,data.fbs,data.restecg,data.thalach,data.exang,data.oldpeak,data.slope,data.ca,data.thal]])
    return {
        "prediction": int(prediction[0])
        }
