
from datetime import datetime


def prevent_intrusion(detection_result, network_data):

    threat_score = detection_result["threat_score"]
    threat_level = detection_result["threat_level"]
    prediction = detection_result["prediction"]

    if prediction == "Normal":
        action = "Allow"
        status = "Traffic Allowed"

    elif threat_score >= 80:
        action = "Block (Simulated)"
        status = "Critical Threat Blocked"

    elif threat_score >= 60:
        action = "Block (Simulated)"
        status = "High Threat Blocked"

    elif threat_score >= 40:
        action = "Monitor"
        status = "Suspicious Traffic Monitored"

    else:
        action = "Alert"
        status = "Low Threat Alert"

    event = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source_ip": network_data.get("source_ip", "Unknown"),
        "destination_ip": network_data.get("destination_ip", "Unknown"),
        "prediction": prediction,
        "threat_score": threat_score,
        "threat_level": threat_level,
        "action": action,
        "status": status
    }

    return event
