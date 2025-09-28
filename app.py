from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# Load trained pipeline (preprocessing + RandomForest)
model = joblib.load("model.pkl")

# Create FastAPI app
app = FastAPI()

# Define input schema
class InsuranceInput(BaseModel):
    age: float
    sex: str
    bmi: float
    children: int
    smoker: str
    region: str

@app.post("/predict")
def predict_cost(data: InsuranceInput):
    # Convert input to DataFrame with proper column names
    input_df = pd.DataFrame([{
        "sex": data.sex,
        "smoker": data.smoker,
        "region": data.region,
        "age": data.age,
        "bmi": data.bmi,
        "children": data.children
    }])

    # Predict
    prediction = model.predict(input_df)[0]

    return {"predicted_medical_cost": float(prediction)}
