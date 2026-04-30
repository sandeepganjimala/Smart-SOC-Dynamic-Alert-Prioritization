# SmartSOC: Algorithmic Alert Prioritization System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Project](https://img.shields.io/badge/Project-SmartSOC-green)
![Status](https://img.shields.io/badge/Status-Academic%20Project-orange)
![Algorithm](https://img.shields.io/badge/Algorithm-Dynamic%20Programming-red)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

**SmartSOC** is an automated Security Operations Center (SOC) framework that combats "alert fatigue" by combining cybersecurity monitoring with advanced Data Structures and Algorithms (DSA). It ingests logs in real-time, detects threats like Brute Force attacks, and uses the **0/1 Knapsack Dynamic Programming algorithm** to mathematically prioritize the most critical threats an analyst should investigate within a limited shift time.

The system simulates **SOC Tier-1 / Tier-2 workflows** by ingesting authentication logs, applying rule-based detection, algorithmically triaging the alerts, correlating security events, and producing actionable incident responses.

The framework supports:
- **Interactive Mode (Real-Time Simulation)**
- **Offline log analysis (fallback mode)**
- **Live ingestion from Windows Event Viewer**

---

# Key Features

- **Algorithmic Alert Prioritization (DSA):** Utilizes the 0/1 Knapsack Dynamic Programming algorithm to optimize threat investigation based on alert severity and resolution time.
- **Windows Security Event analysis** (Event IDs 4624 & 4625)
- **Log normalization** into a common schema
- **Rule-based detection** of suspicious login behavior (e.g., Brute Force, Success after Failure)
- **Correlation** of multiple security signals into high-confidence incidents
- **Explainable alert generation** with evidence
- **Interactive Simulation Mode** for real-time testing and presentation
- **Offline fallback mode** for safe academic evaluation

---

# Project Structure

```
SOC_automation/
├── ingestion/  
│   ├── event_viewer.py  
│   ├── event_export.py  
│   ├── file_fallback.py  
│   ├── interactive_login.py
├── dsa_features.py       # Core DSA Logic (Knapsack Algorithm)
├── detection.py  
├── correlation.py  
├── alerting.py  
├── reporting.py  
├── normalization.py  
├── main.py  
├── users.json            # Credentials for interactive simulation
├── saved_security_logs.json  
├── requirements.txt  
├── README.md  
```

---

# How the System Works

1. **Ingestion**: Logs are ingested interactively, from Windows Event Viewer, or from fallback JSON files.
2. **Normalization**: Events are standardized into a common schema.
3. **Detection**: Rules analyze authentication behavior and assign a `severity_score` and `resolution_time` to each threat.
4. **DSA Prioritization**: The Dynamic Programming engine evaluates all pending detections and selects the optimal subset that maximizes security value without exceeding the analyst's time capacity.
5. **Correlation**: Combines the prioritized signals into major security incidents.
6. **Alerting**: Final alerts and summary reports are generated and printed to the console.

---

# System Architecture

```text
Log Sources (Interactive / Windows Event Viewer / Fallback)
        │  
        ▼  
      Ingestion Layer  
        │  
        ▼  
      Normalization  
        │  
        ▼  
      Detection Engine (Assigns Severity & Time Weights)
        │  
        ▼  
      DSA Prioritization Engine (0/1 Knapsack Algorithm)
        │  
        ▼  
      Correlation Engine  
        │  
        ▼  
      Alert Generation  
```

---

# Requirements

- Python 3.x
- pip
- Windows OS (only required for live Windows Event Viewer ingestion mode)

---

# Setup and Execution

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

By default, `main.py` is set to `interactive` mode. Simply run:

```bash
python main.py
```

The terminal will act as a Real-Time SOC Simulator. You can manually enter usernames and passwords to trigger security events (e.g., enter the wrong password 3 times to trigger a Brute Force detection). The system will process the events in real-time, execute the DSA algorithm, and output the optimized alerts.

*(To change modes, edit line 9 in `main.py` to "fallback", "export", or "live".)*

---

# Detection & DSA Logic

The framework analyzes **Windows authentication events**:

| Event ID | Description |
|--------|-------------|
| 4625 | Failed login attempt |
| 4624 | Successful login |

**Detection rules identify:**
- Multiple failed login attempts from the same IP (Brute Force)
- Successful login after repeated failures

**DSA Knapsack Prioritization:**
Once detections are generated, they are sent to the `dp_alert_prioritization` function. 
- **Value (Severity)**: Each rule has a severity score (e.g., 80 for Brute Force, 100 for Success After Failure).
- **Weight (Time)**: Each rule requires an estimated resolution time (e.g., 30m or 45m).
- **Capacity**: The analyst shift time (e.g., 60 minutes).

The Dynamic Programming algorithm builds a 2D array to find the exact combination of alerts that yields the highest total severity score without exceeding the 60-minute capacity.
TEAM MEMEBERS 
GANJIMALA SANDEEP - AP24110011430
M SATHWIK         - AP24110011403
A SUDHEER         - AP24110011567
M KUSUMANTH       - AP24110011593

