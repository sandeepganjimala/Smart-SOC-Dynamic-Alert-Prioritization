import json
from ingestion.event_viewer import read_security_events

def export_security_logs(output_file="saved_security_logs.json", limit=200):
    events = read_security_events(limit=limit)

    exportable = []
    for e in events:
        exportable.append({
            "timestamp": e["timestamp"].strftime("%Y-%m-%d %H:%M:%S"),
            "event_type": e["event_type"],
            "username": e["username"],
            "ip": e["ip"]
        })

    with open(output_file, "w") as f:
        json.dump(exportable, f, indent=2)

    print(f"[+] Exported {len(exportable)} security events to {output_file}")
