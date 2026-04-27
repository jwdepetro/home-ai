import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Mock dataset (replace later with DB pull)
data = pd.DataFrame(
    {
        "avg_temp": [60, 70, 80, 90],
        "humidity": [30, 40, 50, 20],
        "rain_forecast": [0, 0.2, 0, 0],
        "wind_speed": [5, 10, 7, 12],
        "water_needed": [0.2, 0.4, 0.6, 0.8],
    }
)

X = data[["avg_temp", "humidity", "rain_forecast", "wind_speed"]]
y = data["water_needed"]

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "model.pkl")

print("Model trained and saved!")
