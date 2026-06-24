import streamlit as st
from analyzer import parse_logs, analyze
from mailer import send_report

st.set_page_config(page_title="Logyzer", page_icon="🔒")
st.title("🔒 Logyzer")

threshold = st.sidebar.slider("Failed Login Threshold", 2, 10, 3)

file = st.file_uploader("Upload Log File", ["txt", "log"])

if file:
    df = parse_logs(file)
    failed, ip_count, suspicious, risk = analyze(df, threshold)
    csv_data = df.to_csv(index=False)

    # Metrics
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Logs", len(df))
    c2.metric("Failed Logins", len(failed))
    c3.metric("Risk Level", risk)

    # Threat report
    st.subheader("⚠ Threat Report")
    if len(suspicious):
        for ip, count in suspicious.items():
            st.error(f"Suspicious IP: {ip} — {count} failed attempts (Brute Force?)")
    else:
        st.success("No suspicious activity detected.")

    # Chart
    st.subheader("📊 Failed Login Attempts")
    if len(ip_count):
        st.bar_chart(ip_count)

    # Parsed logs table
    st.subheader("📋 Parsed Logs")
    st.dataframe(df)

    # Download
    st.download_button("📥 Download CSV Report", csv_data, "security_report.csv", "text/csv")

    # Email
    st.subheader("📧 Send Report")
    email = st.text_input("Recipient Email")
    if st.button("Send Report"):
        if email:
            try:
                send_report(csv_data, email, len(df), len(failed), risk, suspicious, ip_count)
                st.success("✅ Report sent successfully!")
            except Exception as e:
                st.error(f"Failed to send: {e}")
        else:
            st.warning("Enter an email address.")

else:
    st.info("Upload a .txt or .log file to start analysis.")
