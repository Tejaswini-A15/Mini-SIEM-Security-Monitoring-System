from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():

    conn = sqlite3.connect("database/siem.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM logs")
    logs = cursor.fetchall()

    cursor.execute("SELECT * FROM alerts")
    alerts = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM logs")
    total_logs = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM alerts")
    total_alerts = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM logs WHERE level='ERROR'")
    total_errors = cursor.fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        logs=logs,
        alerts=alerts,
        total_logs=total_logs,
        total_alerts=total_alerts,
        total_errors=total_errors
    )

if __name__ == "__main__":
    app.run(debug=True)