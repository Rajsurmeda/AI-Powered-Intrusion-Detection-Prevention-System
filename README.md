<div align="center">

# 🛡️ Sentinel AI
### AI-Powered Intrusion Detection & Prevention System

**Intelligent network traffic anomaly detection • Threat scoring • Simulated intrusion prevention • Digital forensics**

<p>
  <img src="https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/Machine_Learning-Isolation_Forest-8B5CF6?style=for-the-badge" alt="Isolation Forest"/>
  <img src="https://img.shields.io/badge/Project-Academic-06B6D4?style=for-the-badge" alt="Academic Project"/>
</p>

*A student-built cybersecurity analytics project for detecting unusual network traffic and demonstrating an Intrusion Detection & Prevention workflow.*

</div>

---

## 📌 Overview

**Sentinel AI** is an AI-powered network security project that analyzes network traffic features to identify potentially anomalous activity. It combines a machine-learning anomaly detection model with a threat-scoring module, a simulated IPS response engine, security event logging, and a digital forensic report generator.

The Streamlit dashboard provides an interactive interface to review traffic statistics, analyze submitted traffic records, inspect security logs, and generate forensic reports.

> ⚠️ **Important:** This is an academic prototype. The dataset is synthetic, and prevention actions are **simulated**. Sentinel AI does not capture live network packets or enforce real firewall blocks.

## ✨ Key Features

- 🧠 **AI Anomaly Detection** — Uses a trained Isolation Forest model to flag unusual traffic patterns.
- 🎯 **Threat Scoring** — Assigns a threat score from 0–100 and maps it to a severity level.
- 🛡️ **Simulated IPS Engine** — Demonstrates Allow, Alert, Monitor, and simulated Block decisions.
- 📊 **Security Dashboard** — Displays traffic distribution, anomaly categories, and event KPIs.
- 🔍 **Network Traffic Analyzer** — Submit network features for model analysis and response evaluation.
- 📋 **Security Event Logging** — Stores analyzed events in a CSV log.
- 🕵️ **Forensic Report Generator** — Produces a consolidated text report from recorded security events.
- 📥 **Export Support** — Download security logs as CSV and forensic reports as TXT.
- 🌌 **Modern UI** — Dark, neon-accented, responsive Streamlit interface.

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application and ML logic |
| Streamlit | Interactive web dashboard |
| Pandas | Dataset and security-log handling |
| Plotly Express | Interactive charts |
| Scikit-learn | Isolation Forest model and evaluation |
| CSV | Synthetic dataset and event log storage |

## 🧠 Machine Learning

Sentinel AI uses **Isolation Forest**, an unsupervised anomaly detection algorithm. It learns patterns from network traffic features and helps identify records that differ from typical traffic behavior.

### Detection workflow

1. Network traffic features are provided to the application.
2. The input is aligned with the features expected by the trained model.
3. Isolation Forest predicts whether the traffic appears normal or anomalous.
4. The threat-scoring module calculates a score and severity.
5. The IPS engine selects a simulated response.
6. The event is saved to the security log for review and reporting.

### Threat severity levels

| Threat Score | Severity |
|---:|---|
| 0–19 | Safe |
| 20–39 | Low |
| 40–59 | Medium |
| 60–79 | High |
| 80–100 | Critical |

### Model evaluation

The project’s reported test evaluation includes the following aggregate metrics:

| Metric | Reported Score |
|---|---:|
| Macro Average (Precision / Recall / F1) | 0.76 / 0.76 / 0.76 |
| Weighted Average (Precision / Recall / F1) | 0.80 / 0.80 / 0.80 |

*These figures are based on the project’s synthetic dataset and its evaluation run. Results on real network traffic may differ substantially.*

## 🗂️ Project Structure

```text
AI_IDS_IPS/
├── app.py
├── data/
│   └── AI_IDS_IPS_Synthetic_Network_Traffic.csv
├── models/
│   └── isolation_forest.pkl
├── src/
│   ├── train_model.py
│   ├── detect_anomaly.py
│   ├── threat_scoring.py
│   ├── ips_engine.py
│   ├── security_logger.py
│   └── forensic_report.py
├── logs/
│   └── security_events.csv
├── requirements.txt
└── README.md
```

*The tree above describes the expected core files. Your local repository may contain additional files or slightly different names.*

## ⚙️ Getting Started

### Prerequisites

- Python 3.11 recommended
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd AI_IDS_IPS
```

Replace `YOUR_USERNAME/YOUR_REPOSITORY` with your GitHub repository path.

### 2. Create a virtual environment

**Windows (PowerShell / CMD):**

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the model (if the model file is not already included)

```bash
python src/train_model.py
```

The trained model is expected to be saved under:

```text
models/isolation_forest.pkl
```

### 5. Launch the dashboard

```bash
python -m streamlit run app.py
```

Streamlit will display a local URL, typically:

```text
http://localhost:8501
```

## 🖥️ Dashboard Modules

| Module | Description |
|---|---|
| **Dashboard** | Overview of dataset traffic types, security events, critical events, and simulated blocks |
| **Network Traffic Detection** | Enter traffic features and run AI anomaly analysis |
| **Security Logs** | Search recorded events and export logs to CSV |
| **Forensic Reports** | Generate, preview, and download a forensic report |

## 🧪 Dataset

The project uses a **synthetic network traffic dataset** for academic demonstration and model development.

- Approximate dataset size: **10,000 records**
- Approximate feature count: **12 columns**
- Labels include normal traffic, suspicious traffic, and zero-day anomaly samples.

Because the dataset is synthetic, it should not be interpreted as a representation of real-world attack prevalence or network conditions.

## 🛡️ IPS Response Demonstration

The IPS module demonstrates response decisions based on the model output and threat score, such as:

- **Allow** — Traffic predicted as normal.
- **Alert** — An anomalous event is surfaced for attention.
- **Monitor** — Traffic is flagged for closer observation.
- **Block (Simulated)** — The system records a simulated blocking action.

No real traffic is blocked by this academic implementation.

## 🧭 System Architecture

```mermaid
flowchart TD
    A[Traffic Features / Synthetic Dataset] --> B[Feature Alignment]
    B --> C[Isolation Forest Model]
    C --> D[Anomaly Prediction]
    D --> E[Threat Scoring: 0–100]
    E --> F[Simulated IPS Decision]
    F --> G[Security Event Logger]
    G --> H[CSV Security Logs]
    H --> I[Forensic Report Generator]
    C --> J[Streamlit Dashboard]
    E --> J
    F --> J
    H --> J
```

## 🔐 Responsible Use & Limitations

- This project is intended for **education, demonstration, and controlled testing**.
- It uses synthetic traffic data; it is not validated for production security environments.
- The application does not currently perform live packet capture.
- IPS actions are simulated and do not configure firewalls or block network connections.
- Anomaly detection can produce false positives and false negatives.
- Do not use this prototype as the sole defense for a real network.

## 🚀 Future Improvements

- Integrate controlled live packet capture for lab environments.
- Add more robust feature extraction and dataset validation.
- Evaluate against public benchmark datasets.
- Add model comparison and explainability.
- Implement authenticated access and role-based permissions.
- Integrate real firewall controls only in a properly authorized test environment.
- Add alert notifications and richer event timelines.

## 👨‍💻 Project

**Sentinel AI — AI-Powered Intrusion Detection & Prevention System for Zero-Day Attacks**

Academic project for **Information Security**.

<div align="center">

### Built with 🧠 AI, 🛡️ Security, and 💻 Python

</div>
