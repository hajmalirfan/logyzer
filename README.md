# 🔒 Logyzer — Cybersecurity Log Analyzer

A lightweight cybersecurity log analyzer built with **Python** and **Streamlit**. Upload `.txt` or `.log` files to instantly detect suspicious activity, brute force attacks, and analyze failed login patterns.

## Features
- 📊 Visual bar charts of failed login attempts by IP
- ⚠️ Automatic brute force detection with configurable threshold
- 📋 Parsed log table with IP, status, and raw log
- 📥 Download results as CSV
- 🎚️ Adjustable failed login threshold via sidebar slider

## Getting Started

### Requirements
```bash
pip install streamlit pandas
```

### Run the App
```bash
streamlit run app.py.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

## Usage
1. Upload a `.txt` or `.log` security log file
2. Adjust the **Failed Login Threshold** in the sidebar
3. View the **Threat Report**, charts, and parsed log table
4. Download the report as CSV

## Sample Log Formats Supported
```
2026-06-18 10:00:00 - Failed login from 192.168.1.50 - Username: admin
Jun 18 10:15:30 sshd: Failed password for invalid user root from 10.0.0.12
192.168.1.50 - [2026-06-18] "POST /login HTTP/1.1" 401 Unauthorized
```
