import re
import pandas as pd


FAIL_KEYWORDS = ["fail", "invalid", "error", "denied"]
IP_PATTERN = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'


def parse_logs(file) -> pd.DataFrame:
    logs = file.read().decode("utf-8", errors="ignore").splitlines()
    rows = []
    for log in logs:
        match = re.search(IP_PATTERN, log)
        ip = match.group() if match else "Unknown"
        status = "Failed" if any(k in log.lower() for k in FAIL_KEYWORDS) else "Success"
        rows.append([ip, status, log])
    return pd.DataFrame(rows, columns=["IP Address", "Status", "Log"])


def analyze(df: pd.DataFrame, threshold: int):
    failed = df[df["Status"] == "Failed"]
    ip_count = failed["IP Address"].value_counts()
    suspicious = ip_count[ip_count >= threshold]
    risk = "HIGH" if len(suspicious) > 0 else "MEDIUM" if len(failed) > 0 else "LOW"
    return failed, ip_count, suspicious, risk
