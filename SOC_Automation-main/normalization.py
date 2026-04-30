def normalize(events):
    normalized = []

    for e in events:
        normalized.append({
            "timestamp": e["timestamp"],
            "source_type": "authentication",
            "event_id": e.get("event_id"),
            "event_name": e.get("event_name"),
            "username": e.get("username", "UNKNOWN"),
            "ip": e.get("ip", "UNKNOWN"),
            "geo_location": e.get("geo_location", "UNKNOWN"),
            "user_agent": e.get("user_agent", "UNKNOWN"),
            "device_id": e.get("device_id", "UNKNOWN"),
            "event_type": e["event_type"],
            "severity": "LOW",
            "raw_event": e
        })

    return normalized
