
import joblib
import pandas as pd

from src.threat_scoring import get_threat_level

MODEL_PATH = "models/isolation_forest.pkl"


def detect_anomaly(network_data):

    saved_data = joblib.load(MODEL_PATH)

    model = saved_data["model"]
    features = saved_data["features"]

    # Prepare input in the exact training feature order
    data = pd.DataFrame([network_data])
    data = data.reindex(columns=features, fill_value=0)

    # AI prediction
    prediction = model.predict(data)[0]

    # Anomaly score
    raw_score = model.decision_function(data)[0]

    # Convert score into threat score
    threat_score = int(max(0, min(100, (0.5 - raw_score) * 100)))

    threat_level = get_threat_level(threat_score)

    return {
        "prediction": "Anomaly" if prediction == -1 else "Normal",
        "threat_score": threat_score,
        "threat_level": threat_level
    }
