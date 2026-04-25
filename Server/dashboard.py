import streamlit as st
import pandas as pd
import json
import time
from pathlib import Path

LOG_FILE = Path("alerts.jsonl")
METRIC_FILE = Path("metrics.json")

st.set_page_config(layout="wide")

st.title("🚨 Quantum-Resilient IDS Dashboard")


def load_alerts():
    if not LOG_FILE.exists():
        return pd.DataFrame()

    rows = []
    with open(LOG_FILE) as f:
        for line in f:
            rows.append(json.loads(line))

    return pd.DataFrame(rows)


def load_metrics():
    if not METRIC_FILE.exists():
        return {}

    return json.loads(METRIC_FILE.read_text())


placeholder = st.empty()

while True:

    df = load_alerts()
    m = load_metrics()

    with placeholder.container():

        if df.empty:
            st.info("Waiting for alerts...")
        else:

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Live Alerts")
                st.dataframe(df.tail(50), use_container_width=True)

            with col2:
                st.subheader("Attack Distribution")
                st.bar_chart(df["label"].value_counts())

            st.subheader("Confidence Timeline")
            st.line_chart(df["confidence"])

        st.divider()

        st.subheader("🔐 Crypto Telemetry")

        c1, c2, c3 = st.columns(3)

        c1.metric("Packets Sent", m.get("packets_sent", 0))
        c2.metric("Encrypt Success", m.get("encrypt_success", 0))
        c3.metric("Encrypt Fail", m.get("encrypt_fail", 0))

    time.sleep(2)
