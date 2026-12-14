
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

from src.forensic_report import generate_forensic_report
from src.detect_anomaly import detect_anomaly
from src.ips_engine import prevent_intrusion
from src.security_logger import save_security_event, load_security_logs


# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Sentinel AI | Security Center",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# PROFESSIONAL CUSTOM CSS
# =========================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
  --bg: #060914; --panel: #0d1426; --panel2: #111b31;
  --line: rgba(148,163,184,.16); --text: #eef2ff; --muted: #94a3b8;
  --purple: #a78bfa; --blue: #60a5fa; --cyan: #22d3ee;
}
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp {
  background:
    radial-gradient(ellipse at 8% 2%, rgba(124,58,237,.18), transparent 34%),
    radial-gradient(ellipse at 92% 10%, rgba(14,165,233,.12), transparent 30%),
    linear-gradient(135deg,#050812 0%,#080e1c 52%,#090d1b 100%);
  color: var(--text);
}
.block-container { padding: 1.6rem 2rem 2.2rem; max-width: 1600px; }
[data-testid="stSidebar"] {
  background: linear-gradient(180deg,rgba(13,20,38,.98),rgba(5,9,20,.99));
  border-right: 1px solid rgba(139,92,246,.22);
}
[data-testid="stSidebar"] > div { padding-top: 1.3rem; }
[data-testid="stSidebar"] h1 {
  font-family:'Space Grotesk',sans-serif!important; font-weight:800!important;
  letter-spacing:-1px; color:#c4b5fd!important;
  text-shadow:0 0 25px rgba(139,92,246,.25);
}
[data-testid="stSidebar"] p, [data-testid="stSidebar"] label { color:#aab8d1!important; }
[data-testid="stSidebar"] [data-testid="stRadio"] > div { gap: .35rem; }
[data-testid="stSidebar"] [role="radiogroup"] label {
  background:rgba(255,255,255,.025); border:1px solid transparent;
  border-radius:12px; padding:10px 12px; transition:.22s ease;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {
  background:rgba(139,92,246,.10); border-color:rgba(167,139,250,.25);
}
h1,h2,h3 { color:#f1f5ff!important; font-family:'Space Grotesk',sans-serif!important; letter-spacing:-.5px; }
p, label, .stCaption { color:#aab6d0; }
hr { border-color:rgba(148,163,184,.14)!important; margin:1.25rem 0!important; }

[data-testid="stMetric"] {
  position:relative; overflow:hidden;
  background:linear-gradient(145deg,rgba(19,29,51,.92),rgba(10,16,30,.96));
  border:1px solid rgba(129,140,248,.19); border-radius:18px;
  padding:18px 20px; box-shadow:0 12px 30px rgba(0,0,0,.18);
  transition:transform .22s ease,border-color .22s ease,box-shadow .22s ease;
}
[data-testid="stMetric"]:before {
  content:""; position:absolute; top:0; left:0; right:0; height:2px;
  background:linear-gradient(90deg,#8b5cf6,#22d3ee); opacity:.85;
}
[data-testid="stMetric"]:hover { transform:translateY(-3px); border-color:rgba(167,139,250,.5); box-shadow:0 16px 34px rgba(76,29,149,.14); }
[data-testid="stMetricLabel"] { color:#9fb0ce!important; font-size:12px!important; font-weight:700!important; letter-spacing:.4px; }
[data-testid="stMetricValue"] { color:#f8fafc!important; font-size:clamp(22px,2.2vw,31px)!important; font-weight:800!important; }
[data-testid="stMetricDelta"] { color:#a78bfa!important; }

div[data-testid="stForm"], [data-testid="stExpander"] {
  background:linear-gradient(145deg,rgba(15,24,43,.92),rgba(9,15,28,.95));
  border:1px solid rgba(148,163,184,.16); border-radius:18px;
}
div[data-testid="stForm"] { padding:24px; }
[data-testid="stExpander"] details { border-radius:16px; }
.stTextInput input,.stNumberInput input, .stTextArea textarea {
  background:rgba(5,10,20,.85)!important; color:#f1f5f9!important;
  border:1px solid #293957!important; border-radius:11px!important;
}
.stTextInput input:focus,.stNumberInput input:focus,.stTextArea textarea:focus {
  border-color:#8b5cf6!important; box-shadow:0 0 0 2px rgba(139,92,246,.14)!important;
}
.stSelectbox div[data-baseweb="select"], .stMultiSelect div[data-baseweb="select"] {
  background:rgba(5,10,20,.85); border-radius:11px;
}
.stButton button,.stFormSubmitButton button,.stDownloadButton button {
  background:linear-gradient(115deg,#7c3aed 0%,#4f46e5 52%,#2563eb 100%);
  color:#fff!important; border:1px solid rgba(196,181,253,.22)!important;
  border-radius:12px!important; font-weight:800!important; letter-spacing:.25px;
  padding: .68rem 1rem; box-shadow:0 7px 20px rgba(79,70,229,.20);
  transition:transform .2s ease,filter .2s ease,box-shadow .2s ease;
}
.stButton button:hover,.stFormSubmitButton button:hover,.stDownloadButton button:hover {
  filter:brightness(1.13); transform:translateY(-2px); box-shadow:0 10px 26px rgba(124,58,237,.3);
}
[data-testid="stDataFrame"] { border:1px solid rgba(148,163,184,.18); border-radius:14px; overflow:hidden; }
[data-testid="stAlert"] { border-radius:14px; border:1px solid rgba(148,163,184,.13); }
.section-label { color:#7c8eae; font-size:10px; text-transform:uppercase; letter-spacing:2.6px; font-weight:800; margin-bottom:7px; }
.hero-card {
  position:relative; overflow:hidden;
  background:linear-gradient(115deg,rgba(25,31,62,.92),rgba(13,23,43,.95) 58%,rgba(10,25,43,.95));
  border:1px solid rgba(139,92,246,.27); border-radius:24px;
  padding:28px 30px; margin:0 0 24px;
  box-shadow:0 20px 55px rgba(0,0,0,.20);
}
.hero-card:after {
  content:""; position:absolute; width:280px;height:280px;right:-90px;top:-150px;
  background:radial-gradient(circle,rgba(34,211,238,.18),transparent 68%);
  pointer-events:none;
}
.hero-card h1 { font-size:clamp(30px,4vw,44px)!important; letter-spacing:-1.6px!important; margin:0 0 4px!important; }
.hero-subtitle { color:#a7b8d6; font-size:14px; line-height:1.6; }
.status-pill {
  display:inline-flex; align-items:center; gap:7px;
  background:rgba(16,185,129,.09); border:1px solid rgba(52,211,153,.26);
  color:#6ee7b7; border-radius:30px; padding:7px 12px;
  font-size:11px; font-weight:800; letter-spacing:.6px;
}
.result-card {
  background:linear-gradient(145deg,rgba(20,30,52,.95),rgba(9,15,29,.96));
  border:1px solid rgba(129,140,248,.22); border-radius:18px;
  padding:20px; box-shadow:0 10px 28px rgba(0,0,0,.16);
}
.result-label { color:#8fa2c2; font-size:11px; font-weight:800; text-transform:uppercase; letter-spacing:1.4px; }
.result-value { color:#f8fafc; font-size:25px; font-weight:900; margin-top:8px; }
[data-testid="stPlotlyChart"] { background:linear-gradient(145deg,rgba(15,23,42,.35),rgba(8,13,25,.18)); border:1px solid rgba(148,163,184,.10); border-radius:17px; padding:8px; }
footer { visibility:hidden; }
@media(max-width:768px) {
 .block-container { padding:1rem .8rem 1.5rem; }
 .hero-card { padding:20px; border-radius:18px; }
 div[data-testid="stForm"] { padding:14px; }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# HELPER FUNCTIONS
# =========================================================
def section_header(title, subtitle=None):
    st.markdown(f"## {title}")
    if subtitle:
        st.caption(subtitle)


def get_dataset():
    return pd.read_csv(
        "data/AI_IDS_IPS_Synthetic_Network_Traffic.csv"
    )


def get_logs():
    try:
        return load_security_logs()
    except Exception:
        return pd.DataFrame()


def create_chart_layout(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#cbd5e1", family="Inter"),
        title_font=dict(color="#f1f5f9", size=17),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#cbd5e1")
        ),
        margin=dict(l=15, r=15, t=55, b=15)
    )
    fig.update_xaxes(
        gridcolor="#26314b",
        zerolinecolor="#26314b"
    )
    fig.update_yaxes(
        gridcolor="#26314b",
        zerolinecolor="#26314b"
    )
    return fig


# =========================================================
# SIDEBAR
# =========================================================
with st.sidebar:

    st.markdown("# 🛡️ Sentinel AI")

    st.caption("AI NETWORK SECURITY CENTER")

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Network Traffic Detection",
            "Security Logs",
            "Forensic Reports"
        ],
        label_visibility="visible"
    )

    st.markdown("---")

    st.markdown(
        """
        <div class="section-label">SYSTEM STATUS</div>
        <span class="status-pill">● SYSTEM READY</span>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.caption("Sentinel AI • IDS / IPS")
    st.caption("AI-Powered Network Security")
    st.caption("Academic Project | Information Security")


# =========================================================
# MAIN HEADER
# =========================================================
st.markdown(
    """
    <div class="hero-card">
        <div class="section-label">SECURITY OPERATIONS CENTER</div>
        <h1 style="margin-bottom:5px;">SENTINEL AI</h1>
        <div class="hero-subtitle">
            Intelligent Intrusion Detection & Prevention System
        </div>
        <br>
        <span class="status-pill">● AI ENGINE READY</span>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# DASHBOARD
# =========================================================
if page == "Dashboard":

    section_header(
        "📊 Security Overview",
        "Network traffic intelligence and threat analytics."
    )

    df = get_dataset()
    logs = get_logs()

    # Dynamic dataset metrics
    total_traffic = len(df)

    normal_traffic = (
        df["label"].astype(str).str.lower() == "normal"
    ).sum()

    suspicious_traffic = (
        df["label"].astype(str).str.lower() == "suspicious"
    ).sum()

    zero_day_traffic = (
        df["label"].astype(str).str.lower()
        .isin(["zero-day anomaly", "zero_day_anomaly"])
    ).sum()

    total_events = len(logs)

    critical_events = 0
    blocked_events = 0

    if not logs.empty:
        if "threat_level" in logs.columns:
            critical_events = (
                logs["threat_level"].astype(str).str.lower()
                == "critical"
            ).sum()

        if "action" in logs.columns:
            blocked_events = (
                logs["action"].astype(str).str.contains(
                    "Block", case=False, na=False
                )
            ).sum()

    # KPI cards
    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Network Traffic",
        f"{total_traffic:,}",
        "Dataset Records"
    )

    c2.metric(
        "Normal Traffic",
        f"{normal_traffic:,}",
        "Benign"
    )

    c3.metric(
        "Suspicious Traffic",
        f"{suspicious_traffic:,}",
        "Potential Threats"
    )

    c4.metric(
        "Zero-Day Anomalies",
        f"{zero_day_traffic:,}",
        "Anomaly Samples"
    )

    st.markdown("<br>", unsafe_allow_html=True)

    c5, c6, c7 = st.columns(3)

    c5.metric("Security Events", total_events)
    c6.metric("Critical Events", critical_events)
    c7.metric("Simulated Blocks", blocked_events)

    st.markdown("---")

    # Charts
    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 📈 Traffic Distribution")

        traffic_counts = (
            df["label"]
            .value_counts()
            .reset_index()
        )

        traffic_counts.columns = ["Traffic Type", "Count"]

        fig = px.pie(
            traffic_counts,
            names="Traffic Type",
            values="Count",
            hole=0.65,
            color_discrete_sequence=[
                "#8b5cf6",
                "#06b6d4",
                "#f43f5e",
                "#f59e0b"
            ]
        )

        fig.update_traces(
            textposition="outside",
            textinfo="label+percent",
            marker=dict(line=dict(color="#0b1122", width=3))
        )

        fig = create_chart_layout(fig)

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.markdown("### 🚨 Threat Category Analytics")

        fig2 = px.bar(
            traffic_counts,
            x="Traffic Type",
            y="Count",
            color="Traffic Type",
            text="Count",
            color_discrete_sequence=[
                "#8b5cf6",
                "#06b6d4",
                "#f43f5e",
                "#f59e0b"
            ]
        )

        fig2.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        fig2 = create_chart_layout(fig2)

        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")

    st.markdown("### 🛡️ Recent Security Events")

    if not logs.empty:

        st.dataframe(
            logs.tail(5),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No security events recorded yet.")


# =========================================================
# NETWORK TRAFFIC DETECTION
# =========================================================
elif page == "Network Traffic Detection":

    section_header(
        "🔍 AI Network Traffic Analyzer",
        "Analyze network traffic features using the trained Isolation Forest model."
    )

    st.info(
        "Enter traffic details below. The AI model will analyze the input "
        "and the IPS engine will determine the simulated response."
    )

    with st.form("traffic_form"):

        st.markdown("### 🌐 Network Information")

        col1, col2 = st.columns(2)

        with col1:

            source_ip = st.text_input(
                "Source IP Address",
                "192.168.1.10"
            )

            destination_ip = st.text_input(
                "Destination IP Address",
                "192.168.1.20"
            )

            protocol = st.selectbox(
                "Network Protocol",
                ["TCP", "UDP", "ICMP"]
            )

            source_port = st.number_input(
                "Source Port",
                0,
                65535,
                443
            )

        with col2:

            destination_port = st.number_input(
                "Destination Port",
                0,
                65535,
                80
            )

            packet_size = st.number_input(
                "Packet Size (Bytes)",
                1,
                65535,
                1200
            )

            flow_duration = st.number_input(
                "Flow Duration (Seconds)",
                0.01,
                3600.0,
                2.5
            )

            request_frequency = st.number_input(
                "Request Frequency",
                1,
                10000,
                20
            )

        st.markdown("### 📡 Traffic Behavior")

        col1, col2 = st.columns(2)

        with col1:
            tcp_flags = st.number_input(
                "TCP Flags Numeric",
                0,
                255,
                18
            )

        with col2:
            payload_entropy = st.number_input(
                "Payload Entropy",
                0.0,
                8.0,
                4.2
            )

        submit = st.form_submit_button(
            "🚀 ANALYZE NETWORK TRAFFIC",
            use_container_width=True
        )

    if submit:

        network_data = {
            "source_ip": source_ip,
            "destination_ip": destination_ip,
            "protocol": protocol,
            "source_port": source_port,
            "destination_port": destination_port,
            "packet_size_bytes": packet_size,
            "flow_duration_seconds": flow_duration,
            "request_frequency": request_frequency,
            "tcp_flags_numeric": tcp_flags,
            "payload_entropy": payload_entropy
        }

        try:

            result = detect_anomaly(network_data)

            event = prevent_intrusion(
                result,
                network_data
            )

            save_security_event(event)

            st.markdown("---")

            st.markdown("## 🧠 AI Analysis Results")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Prediction",
                result["prediction"]
            )

            col2.metric(
                "Threat Score",
                f'{result["threat_score"]}/100'
            )

            col3.metric(
                "Threat Level",
                result["threat_level"]
            )

            col4.metric(
                "IPS Action",
                event["action"]
            )

            if result["prediction"] == "Anomaly":

                st.error(
                    "⚠️ Anomalous network traffic detected!"
                )

            else:

                st.success(
                    "✅ Network traffic appears normal."
                )

            st.warning(f"IPS Status: {event['status']}")

            st.success(
                "Security event successfully recorded in logs."
            )

            with st.expander("View Submitted Network Details"):

                st.json(network_data)

        except Exception as e:

            st.error(f"Analysis failed: {e}")


# =========================================================
# SECURITY LOGS
# =========================================================
elif page == "Security Logs":

    section_header(
        "📋 Security Event Logs",
        "Review and export previously recorded security events."
    )

    logs = get_logs()

    if not logs.empty:

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Events", len(logs))

        if "threat_level" in logs.columns:
            critical_count = (
                logs["threat_level"].astype(str).str.lower()
                == "critical"
            ).sum()
        else:
            critical_count = 0

        if "action" in logs.columns:
            blocked_count = (
                logs["action"].astype(str).str.contains(
                    "Block", case=False, na=False
                )
            ).sum()
        else:
            blocked_count = 0

        col2.metric("Critical Threats", critical_count)
        col3.metric("Blocked (Simulated)", blocked_count)

        st.markdown("---")

        st.markdown("### 🔎 Recorded Events")

        search = st.text_input(
            "Search logs by IP, prediction, action or threat level"
        )

        filtered_logs = logs.copy()

        if search:
            mask = filtered_logs.astype(str).apply(
                lambda col: col.str.contains(
                    search,
                    case=False,
                    na=False
                )
            ).any(axis=1)

            filtered_logs = filtered_logs[mask]

        st.dataframe(
            filtered_logs,
            use_container_width=True,
            hide_index=True
        )

        csv_data = filtered_logs.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="📥 Download Security Logs CSV",
            data=csv_data,
            file_name="sentinel_security_logs.csv",
            mime="text/csv",
            use_container_width=True
        )

    else:

        st.info("No security events recorded yet.")


# =========================================================
# FORENSIC REPORTS
# =========================================================
elif page == "Forensic Reports":

    section_header(
        "🕵️ Digital Forensic Reports",
        "Generate, review and export reports based on security event logs."
    )

    st.markdown(
        """
        <div class="hero-card">
            <h3>📄 Forensic Report Generator</h3>
            <div class="hero-subtitle">
                Generate a consolidated report containing security events,
                threat severity, simulated prevention actions and event details.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(
        "📄 GENERATE FORENSIC REPORT",
        use_container_width=True
    ):

        report = generate_forensic_report()

        st.session_state["forensic_report"] = report

    if "forensic_report" in st.session_state:

        report = st.session_state["forensic_report"]

        st.markdown("### Report Preview")

        st.text_area(
            "Forensic Report",
            report,
            height=450
        )

        st.download_button(
            label="📥 DOWNLOAD FORENSIC REPORT",
            data=report,
            file_name="Sentinel_AI_Forensic_Report.txt",
            mime="text/plain",
            use_container_width=True
        )


# =========================================================
# FOOTER
# =========================================================
st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#64748b; font-size:12px;">
        🛡️ Sentinel AI | AI-Powered IDS & IPS<br>
        Academic Information Security Project<br>
        Threat Prevention Actions are Simulated
    </div>
    """,
    unsafe_allow_html=True
)
