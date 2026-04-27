from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import joblib
from db import SessionLocal
from models import Feature, Prediction

app = FastAPI()
model = joblib.load("model.pkl") if True else None


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/predict")
def predict(feature: dict, db: Session = Depends(get_db)):
    X = [
        [
            feature["avg_temp"],
            feature["humidity"],
            feature["rain_forecast"],
            feature["wind_speed"],
        ]
    ]

    prediction = model.predict(X)[0]
    pred = Prediction(water_needed=prediction)
    db.add(pred)
    db.commit()

    return {"water_needed": prediction}
