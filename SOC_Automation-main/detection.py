from collections import defaultdict

def detect_bruteforce(events, threshold=3):
    failures = defaultdict(int)
    detections = []

    for e in events:
        if e["event_type"] == "FAILED_LOGIN":
            key = (e["username"], e["ip"])
            failures[key] += 1

            if failures[key] == threshold:
                detections.append({
                    "rule": "Brute Force Suspected",
                    "confidence": "MEDIUM",
                    "evidence": e,
                    "severity_score": 80,
                    "resolution_time": 30  # Estimated minutes to resolve
                })
    return detections


def detect_success_after_failure(events):
    seen_failures = set()
    detections = []

    for e in events:
        key = (e["username"], e["ip"])

        if e["event_type"] == "FAILED_LOGIN":
            seen_failures.add(key)

        if e["event_type"] == "SUCCESS_LOGIN" and key in seen_failures:
            detections.append({
                "rule": "Success After Failures",
                "confidence": "HIGH",
                "evidence": e,
                "severity_score": 100,
                "resolution_time": 45  # Estimated minutes to resolve
            })

    return detections
