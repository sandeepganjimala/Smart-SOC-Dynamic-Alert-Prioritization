def correlate(detections):
    if len(detections) >= 1:
        return [{
            "alert_name": "Suspicious Authentication Activity Detected",
            "severity": "HIGH",
            "detections": detections
        }]
    return []
