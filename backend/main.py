import joblib
from fastapi import FastAPI, FastAPI
from pydantic import BaseModel
import pandas as pd

model = joblib.load('model.pkl')
app=FastAPI()


class heartData(BaseModel):
    age:int 
    sex:int
    cp:int
    trestbps:int
    chol:int
    fbs:int
    restecg:int
    thalach:int
    exang:int
    oldpeak:float
    slope:int
    ca:int
    thal:int

@app.get('/')
def home():
    return{"message":"heart disease prediction api running"}

@app.post("/predict")
def predict_disease(data:heartData):
    try:
        #change to key and value 
        input_dict=data.model_dump()

        #change the key value into dataframe
        input_data=pd.DataFrame([input_dict])

        prediction=model.predict(input_data)
        prediction=int(prediction[0])

        print("prediction:",prediction)

        if prediction == 1:
            return{
                "message":"you have heart disease"
            }
        else:

            return{
                "message":"you are okay"
            }
        
    #finding error
    except Exception as e:
        print("Error:",repr(e))

        return{
            "error":repr(e)
        }




