import streamlit as st
import pandas as pd
import re

st.set_page_config(page_title="Log Analyzer", page_icon="🔒")

st.title("🔒 Logyzer")

threshold = st.sidebar.slider("Failed Login Threshold", 2, 10, 3)

file = st.file_uploader("Upload Log File", ["txt", "log"])

if file:

    logs = file.read().decode("utf-8").splitlines()

    data = []

    for log in logs:
        ip = re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', log)
        ip = ip.group() if ip else "Unknown"

        status = "Failed" if any(
            x in log.lower()
            for x in ["fail", "invalid", "error", "denied"]
        ) else "Success"

        data.append([ip, status, log])

    df = pd.DataFrame(
        data,
        columns=["IP Address", "Status", "Log"]
    )

    failed = df[df["Status"] == "Failed"]

    ip_count = failed["IP Address"].value_counts()

    suspicious = ip_count[ip_count >= threshold]

    risk = (
        "HIGH" if len(suspicious) > 0
        else "MEDIUM" if len(failed) > 0
        else "LOW"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Logs", len(df))
    c2.metric("Failed Logins", len(failed))
    c3.metric("Risk Level", risk)

    st.subheader("⚠ Threat Report")

    if len(suspicious):
        for ip, count in suspicious.items():
            st.error(
                f"Suspicious IP: {ip}\n\n"
                f"Failed Attempts: {count}\n\n"
                f"Possible Brute Force Attack"
            )
    else:
        st.success("No suspicious activity detected")

    st.subheader("📊 Failed Login Attempts")
    if len(ip_count):
        st.bar_chart(ip_count)

    st.subheader("📋 Parsed Logs")
    st.dataframe(df)

    st.download_button(
        "Download CSV",
        df.to_csv(index=False),
        "security_report.csv",
        "text/csv"
    )

else:
    st.info("Upload a .txt or .log file to start analysis.")