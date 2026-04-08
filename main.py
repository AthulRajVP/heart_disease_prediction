from fastapi import FastAPI
from logic.schema import HeartInput
import pickle

app = FastAPI()

# Load ML model
model = pickle.load(open("logic/model.pkl", "rb"))

@app.get("/")
def home():
    return {"message": "Heart Disease Prediction API Running"}

@app.post("/predict")
def predict(data: HeartInput):

    input_data = [[
        data.age,
        data.sex,
        data.cp,
        data.trestbps,
        data.chol,
        data.fbs,
        data.restecg,
        data.thalach,
        data.exang,
        data.oldpeak,
        data.slope,
        data.ca,
        data.thal
    ]]

    prediction = model.predict(input_data)

    return {"prediction": int(prediction[0])}
    