import win32evtlog
from datetime import datetime

SECURITY_LOG = "Security"

def read_security_events(limit=100):
    server = 'localhost'
    logtype = SECURITY_LOG
    hand = win32evtlog.OpenEventLog(server, logtype)
    flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ

    events = []
    total = 0

    while True:
        records = win32evtlog.ReadEventLog(hand, flags, 0)
        if not records:
            break

        for event in records:
            if total >= limit:
                return events

            event_id = event.EventID & 0xFFFF
            if event_id in [4624, 4625]:  # Success / Failed logon
                events.append({
                    "timestamp": event.TimeGenerated,
                    "source": "auth",
                    "event_id": event_id,
                    "event_type": "SUCCESS_LOGIN" if event_id == 4624 else "FAILED_LOGIN",
                    "username": event.StringInserts[5] if event.StringInserts else "UNKNOWN",
                    "ip": event.StringInserts[18] if event.StringInserts and len(event.StringInserts) > 18 else "UNKNOWN"
                })
                total += 1

    return events
