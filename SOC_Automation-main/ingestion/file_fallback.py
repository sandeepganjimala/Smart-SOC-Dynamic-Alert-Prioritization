import json
from datetime import datetime

def read_saved_logs(path):
    with open(path, "r") as f:
        data = json.load(f)

    events = []
    for e in data:
        events.append({
            "timestamp": datetime.strptime(e["timestamp"], "%Y-%m-%d %H:%M:%S"),
            "source": "auth",
            "event_id": e["event_id"],
            "event_name": e["event_name"],
            "event_type": e["event_type"],
            "username": e["username"],
            "ip": e["ip_address"]
        })

    return events
