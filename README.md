# Mini SIEM – Security Monitoring and Alert Detection System

## Project Overview

Mini SIEM is a Python-based Security Information and Event Management system developed to collect, store, analyze and monitor log data.

The system identifies security-related events from log files, detects suspicious activities using predefined rules, generates alerts with different severity levels and displays the results through a web-based dashboard.

## Features

- **Log Collection:** Reads log entries from sample log files.
- **Log Storage:** Stores log records in an SQLite database.
- **Error Detection:** Identifies ERROR-level log entries.
- **Failed Login Detection:** Identifies failed login events and generates critical alerts.
- **Alert Generation:** Generates HIGH and CRITICAL severity alerts.
- **Security Dashboard:** Displays total logs, alerts and error statistics.
- **Log Monitoring:** Displays collected logs and generated alerts in tables.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS

## Project Structure

```text
MiniSIEM/
│
├── alerts.py
├── analyzer.py
├── app.py
├── collector.py
├── config.py
├── database.py
├── view_alerts.py
│
├── database/
│
├── logs/
│   └── sample.log
│
├── reports/
│
├── static/
│
└── templates/
    └── index.html
```

## How the Project Works

1. The log collector reads entries from the sample log file.
2. Log entries are separated into date, time, level and message.
3. The collected logs are stored in an SQLite database.
4. The analyzer checks stored logs against predefined detection rules.
5. ERROR-level events generate HIGH-severity alerts.
6. Failed login events generate CRITICAL-severity alerts.
7. The Flask application retrieves logs and alerts from the database.
8. The dashboard displays security statistics, logs and alerts.

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Tejaswini-A15/Mini-SIEM-Security-Monitoring-System.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Mini-SIEM-Security-Monitoring-System
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Flask

```bash
pip install Flask
```

### Step 6: Initialize the Database

```bash
python database.py
```

### Step 7: Collect Logs

```bash
python collector.py
```

### Step 8: Analyze Security Events

```bash
python analyzer.py
```

### Step 9: View Generated Alerts (Optional)

```bash
python view_alerts.py
```

### Step 10: Run the Web Dashboard

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000/

## Learning Outcomes

- Understanding the fundamentals of SIEM systems.
- Learning log collection and security event analysis.
- Implementing basic security detection rules.
- Working with Python and SQLite databases.
- Generating security alerts based on event severity.
- Developing a web-based security monitoring dashboard using Flask.

## Future Enhancements

- Real-time log monitoring.
- Advanced threat detection mechanisms.
- IP-based suspicious activity detection.
- Graphical security analytics.
- Improved alert management.
- Exportable security reports.

## Disclaimer

This project is developed for educational purposes as a basic SIEM prototype. It is not intended to replace enterprise-grade security monitoring solutions.
