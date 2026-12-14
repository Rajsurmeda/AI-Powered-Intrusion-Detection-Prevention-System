
import os
import pandas as pd

LOG_PATH = "logs/security_events.csv"


def save_security_event(event):

    os.makedirs("logs", exist_ok=True)

    df = pd.DataFrame([event])

    if os.path.exists(LOG_PATH):
        df.to_csv(LOG_PATH, mode="a", header=False, index=False)
    else:
        df.to_csv(LOG_PATH, index=False)

    return "Security Event Saved Successfully"


def load_security_logs():

    if os.path.exists(LOG_PATH):
        return pd.read_csv(LOG_PATH)

    return pd.DataFrame(
        columns=[
            "timestamp",
            "source_ip",
            "destination_ip",
            "prediction",
            "threat_score",
            "threat_level",
            "action",
            "status"
        ]
    )
