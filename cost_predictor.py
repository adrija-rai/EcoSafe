import joblib
import pandas as pd

# ---------------------------------------
# Load AI Model
# ---------------------------------------

model = joblib.load("ml_models/repair_cost_model.pkl")


# ---------------------------------------
# Predict Repair Cost
# ---------------------------------------

def predict_repair_cost(
    severity,
    area_percentage,
    pothole_count
):

    data = pd.DataFrame([{
        "severity": severity,
        "area_percentage": area_percentage,
        "pothole_count": pothole_count
    }])

    prediction = model.predict(data)[0]

    return int(prediction)