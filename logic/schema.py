from pydantic import BaseModel

class HeartInput(BaseModel):
    age:int
    sex:int
    cp:int
    trestbps:float
    chol:int
    fbs:int
    restecg:float
    thalach:float
    exang:int
    oldpeak:float
    slope:int
    ca:float
    thal:float
