from fastapi import FastAPI
from pydantic import BaseModel
from typing import Literal
import skops.io as sio

MODEL_PATH = "models/model.skops"

model = sio.load(MODEL_PATH, trusted=['sklearn._loss.link.IdentityLink', 'sklearn._loss.link.Interval', 'sklearn._loss.loss.HalfSquaredError'])

app = FastAPI()

class BeneficiaryInput(BaseModel):
    age: int
    bmi: float
    children: int
    gender: Literal['male', 'female']
    smoker: Literal['yes', 'no']
    region: Literal['southwest', 'southeast', 'northwest', 'northeast']

@app.post("/predict")
def predict(input_data: BeneficiaryInput):
    data = [
        [
            input_data.age,
            input_data.bmi,
            input_data.children,
            int(input_data.gender == 'male'),
            int(input_data.smoker == 'yes'),
            int(input_data.region == 'northwest'),
            int(input_data.region == 'southeast'),
            int(input_data.region == 'southwest')
        ]
    ]

    prediction = model.predict(data)
    return {
        "prediction": int(prediction[0])
    }
