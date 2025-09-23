from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()

#load model
model = joblib.load("models/student_model.pkl")

class StudentData(BaseModel):
    age: int
    Medu: int
    Fedu: int
    studytime: int
    failures: int
    absences: int

@app.post("/predict")
def predict(data: StudentData):
    df = pd.DataFrame([data.dict()])
    prediction = model.predict(df)[0]
    result = "Pass the exam :)" if prediction == 1 else "❌ Fail the exam!"
    return {"prediction": result}
