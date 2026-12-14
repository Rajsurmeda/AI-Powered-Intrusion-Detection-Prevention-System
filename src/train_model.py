
import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import IsolationForest
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "AI_IDS_IPS_Synthetic_Network_Traffic.csv"
MODEL_PATH = BASE_DIR / "models" / "isolation_forest.pkl"

# Load dataset
df = pd.read_csv(DATA_PATH)

# Remove unnecessary columns
df = df.drop(columns=[
    "timestamp",
    "source_ip",
    "destination_ip"
])

# Encode protocol
df = pd.get_dummies(
    df,
    columns=["protocol"],
    dtype=int
)

# Convert labels to binary:
# Normal = 0
# Any anomaly = 1

y = (df["label"] != "Normal").astype(int)

X = df.drop(columns=["label"])

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# Isolation Forest Model
model = IsolationForest(
    n_estimators=100,
    contamination=0.30,
    random_state=42
)

# Train AI model
model.fit(X_train)

# Predictions
predictions = model.predict(X_test)

# Convert:
#  1 = Normal
# -1 = Anomaly

y_pred = (predictions == -1).astype(int)

# Evaluation
accuracy = accuracy_score(y_test, y_pred)

print("\n===== SENTINEL AI MODEL RESULTS =====")

print("\nAccuracy:")
print(f"{accuracy * 100:.2f}%")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        target_names=["Normal", "Anomaly"]
    )
)

# Save model
joblib.dump(
    {
        "model": model,
        "features": X.columns.tolist()
    },
    MODEL_PATH
)

print("\nAI Model Saved Successfully!")
print(f"Location: {MODEL_PATH}")
