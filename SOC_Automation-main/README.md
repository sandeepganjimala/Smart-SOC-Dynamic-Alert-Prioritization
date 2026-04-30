# SOC Automation Framework for Log Correlation and Threat Detection

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Project](https://img.shields.io/badge/Project-SOC%20Automation-green)
![Status](https://img.shields.io/badge/Status-Academic%20Project-orange)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

This project implements a **Python-based SOC (Security Operations Center) Automation Framework** designed to analyze Windows authentication logs, detect suspicious activity, and generate explainable security alerts.

The system simulates **SOC Tier-1 / Tier-2 workflows** by ingesting authentication logs, applying rule-based detection, correlating security events, and producing actionable alerts.

The framework supports both:

- **Offline log analysis (fallback mode)**
- **Live ingestion from Windows Event Viewer**

---

# Features

- Windows Security Event analysis (**Event IDs 4624 & 4625**)
- Log normalization into a common schema
- Rule-based detection of suspicious login behavior
- Correlation of multiple security signals
- Explainable alert generation with evidence
- Offline fallback mode for safe academic evaluation
- Optional live ingestion from Windows Event Viewer

---

# Project Structure

SOC_automation/

├── ingestion/  
│   ├── event_viewer.py  
│   ├── event_export.py  
│   ├── file_fallback.py  

├── detection.py  
├── correlation.py  
├── alerting.py  
├── reporting.py  
├── normalization.py  
├── main.py  

├── saved_security_logs.json  
├── requirements.txt  
├── README.md  

---

# How the System Works

1. Logs are ingested from **Windows Event Viewer** or **fallback JSON files**
2. Events are normalized into a common schema
3. Detection rules analyze authentication behavior
4. Correlation combines multiple suspicious signals
5. Alerts and summary reports are generated

---

# System Architecture

Windows Event Viewer / Fallback Logs  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Ingestion Layer  
(event_viewer / fallback)  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Normalization  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Detection Engine  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Correlation Engine  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Alert Generation  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;│  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;▼  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Reporting Module  

This architecture separates **log ingestion from detection logic**, allowing the framework to support multiple log sources without modifying the security analysis pipeline.

---

# Requirements

- Python 3.x
- pip
- Windows OS (for live ingestion mode)

---

# Setup and Installation

## Step 1 — Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

## Step 2 — Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 3 — Run the Project

Ensure the project runs in fallback mode inside `main.py`:

```python
MODE = "fallback"
```

Then run:

```bash
python main.py
```

---

# Detection Logic

The framework focuses on analyzing **Windows authentication events**.

| Event ID | Description |
|--------|-------------|
| 4625 | Failed login attempt |
| 4624 | Successful login |

Detection rules identify:

- Multiple failed login attempts from the same IP
- Successful login after repeated failures
- Suspicious authentication patterns

Each alert contains:

- Event ID  
- Event name  
- Username  
- Source IP address  
- Timestamp  
- Detection rule triggered  

---

# Operating Modes

## Fallback Mode (Recommended)

- Does **not require administrator privileges**
- Reads logs from `saved_security_logs.json`
- Used for testing and academic evaluation

---

## Live Mode

Reads authentication logs directly from **Windows Event Viewer**.

Requirements:

- `pywin32`
- Administrator privileges

---

## Export Mode

Export mode bridges live ingestion and offline analysis.

Process:

1. Reads logs from Windows Event Viewer
2. Saves them to `saved_security_logs.json`
3. Processes them using the same detection pipeline

---

# Example Output

```
ALERT GENERATED
Severity: HIGH
Rule: Success After Failed Logins
User: alice
IP Address: XXX.XXX.XXX.XXX
Event ID: 4624
Timestamp: YYYY-MM-DD HH:MM:SS

REPORT SUMMARY
Events processed: 4
Detections triggered: 1
```

---

# Screenshots

Screenshots of execution output can be added in the **screenshots/** folder.

Example:

screenshots/output.png

Then reference it in the README:

```md
![Demo Output](screenshots/output.png)
```

---

# Limitations and Future Enhancements

Current limitations:

- Live log ingestion requires administrator privileges
- Detection rules currently focus only on authentication events

Future improvements may include:

- Threat intelligence integration
- Email or messaging alerts
- Dashboard visualization
- Additional detection rules
- Integration with SIEM platforms

---

# Author

**Voddiraju Sriman Rutvik**  
B.Tech Computer Science and Engineering  
SRM University AP

---

# License

This project is created for **academic and educational purposes**.
