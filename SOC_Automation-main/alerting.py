import json
from datetime import datetime

def send_alert(alert):
    alert_data = {
        "alert_id": f"ALERT-{int(datetime.now().timestamp())}",
        "severity": alert["severity"],
        "description": alert["alert_name"],
        "detections": []
    }

    for d in alert["detections"]:
        event = d["evidence"]
        alert_data["detections"].append({
            "rule": d["rule"],
            "event_id": event.get("event_id"),
            "event_name": event.get("event_name"),
            "username": event.get("username"),
            "ip_address": event.get("ip"),
            "geo_location": event.get("geo_location"),
            "user_agent": event.get("user_agent"),
            "device_id": event.get("device_id"),
            "timestamp": str(event.get("timestamp")),
            "response_action": "BLOCK_IP" if d["rule"] == "Brute Force Suspected" else "ACCOUNT_LOCKOUT"
        })

    print("\n" + "!" * 60)
    print("!!! [CYBER-SECURITY INCIDENT DETECTED] !!!".center(60))
    print("!" * 60)
    print(f"ID: {alert_data['alert_id']} | Severity: {alert_data['severity']}")
    print(f"Description: {alert_data['description']}")
    print("-" * 60)
    for det in alert_data["detections"]:
        print(f"  [>] Rule: {det['rule']}")
        print(f"  [>] User: {det['username']} | IP: {det['ip_address']} ({det['geo_location']})")
        print(f"  [>] Device: {det['device_id']}")
        print(f"  [>] Action: {det['response_action']}")
    print("-" * 60)
    print("!" * 60 + "\n")

    with open("alerts.json", "a") as f:
        f.write(json.dumps(alert_data) + "\n")
