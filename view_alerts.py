import sqlite3

conn = sqlite3.connect("database/siem.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM alerts")

alerts = cursor.fetchall()

print("======= ALERTS =======")

for alert in alerts:
    print(alert)

conn.close()