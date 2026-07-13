import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

# -----------------------------
# Load Dataset
# -----------------------------

data = pd.read_csv("ml_models/repair_cost_dataset.csv")

# Features
X = data[["severity", "area_percentage", "pothole_count"]]

# Target
y = data["repair_cost"]

# -----------------------------
# Train Model
# -----------------------------

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# -----------------------------
# Save Model
# -----------------------------

joblib.dump(model, "ml_models/repair_cost_model.pkl")

print("✅ Repair Cost AI Model Trained Successfully!")