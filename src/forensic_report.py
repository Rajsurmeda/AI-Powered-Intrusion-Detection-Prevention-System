
from datetime import datetime
from src.security_logger import load_security_logs


def generate_forensic_report():

    logs = load_security_logs()

    if logs.empty:
        return "No security events available for forensic analysis."

    total_events = len(logs)

    anomalies = len(
        logs[logs["prediction"] == "Anomaly"]
    )

    normal_events = len(
        logs[logs["prediction"] == "Normal"]
    )

    critical_events = len(
        logs[logs["threat_level"] == "Critical"]
    )

    high_events = len(
        logs[logs["threat_level"] == "High"]
    )

    blocked_events = len(
        logs[logs["action"] == "Block (Simulated)"]
    )

    monitored_events = len(
        logs[logs["action"] == "Monitor"]
    )

    avg_threat_score = logs["threat_score"].mean()

    report = f"""
=========================================
       SENTINEL AI FORENSIC REPORT
=========================================

Report Generated:
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

-----------------------------------------
SECURITY EVENT SUMMARY
-----------------------------------------

Total Events: {total_events}
Normal Events: {normal_events}
Anomalies Detected: {anomalies}

Critical Threats: {critical_events}
High Threats: {high_events}

Simulated Blocks: {blocked_events}
Monitored Events: {monitored_events}

Average Threat Score: {avg_threat_score:.2f}/100

-----------------------------------------
RECENT SECURITY EVENTS
-----------------------------------------

{logs.tail(10).to_string(index=False)}

-----------------------------------------
END OF FORENSIC REPORT
-----------------------------------------
"""

    return report
