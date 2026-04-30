from ingestion.file_fallback import read_saved_logs

from normalization import normalize
from detection import detect_bruteforce, detect_success_after_failure
from correlation import correlate
from alerting import send_alert
from reporting import report
from dsa_features import dp_alert_prioritization

MODE = "interactive"
# options: "live", "export", "fallback", "interactive"

def run_pipeline(events):
    normalized = normalize(events)

    detections = []
    detections += detect_bruteforce(normalized)
    detections += detect_success_after_failure(normalized)

    print(f"\n--- [DSA Feature: Alert Prioritization (0/1 Knapsack)] ---")
    print(f"Original Detections Count: {len(detections)}")
    
    # Assume the SOC Analyst has only 60 minutes to handle alerts right now
    time_capacity_minutes = 60
    max_severity, optimized_detections = dp_alert_prioritization(detections, time_capacity_minutes)
    
    print(f"Optimized Selection: {len(optimized_detections)} alerts chosen to maximize severity within {time_capacity_minutes} minutes.")
    print(f"Total Maximized Severity Score: {max_severity}")
    for det in optimized_detections:
        print(f"  -> Selected: {det['rule']} | Severity: {det.get('severity_score')} | Time Needed: {det.get('resolution_time')}m")
    print(f"----------------------------------------------------------\n")

    # Correlate only the prioritized, high-value alerts
    alerts = correlate(optimized_detections)

    for alert in alerts:
        send_alert(alert)

def main():
    if MODE == "live":
        from ingestion.event_viewer import read_security_events
        raw_events = read_security_events()

    elif MODE == "export":
        from ingestion.event_export import export_security_logs
        export_security_logs()
        raw_events = read_saved_logs("saved_security_logs.json")

    elif MODE == "interactive":
        from ingestion.interactive_login import simulate_logins
        raw_events = simulate_logins(run_pipeline)

    else:  # fallback
        raw_events = read_saved_logs("saved_security_logs.json")

    if MODE != "interactive":
        run_pipeline(raw_events)
        report(normalize(raw_events), []) # simplified report for batch

if __name__ == "__main__":
    main()
