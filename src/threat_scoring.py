
def calculate_threat_score(anomaly_score):
    """
    Convert anomaly score into threat score (0-100).
    Higher anomaly score means higher threat.
    """

    threat_score = int(anomaly_score * 100)

    # Keep score within 0-100 range
    threat_score = max(0, min(100, threat_score))

    return threat_score


def get_threat_level(threat_score):

    if threat_score >= 80:
        return "Critical"

    elif threat_score >= 60:
        return "High"

    elif threat_score >= 40:
        return "Medium"

    elif threat_score >= 20:
        return "Low"

    else:
        return "Safe"
