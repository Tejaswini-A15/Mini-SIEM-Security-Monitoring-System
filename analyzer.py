import sqlite3

# Connect to database
conn = sqlite3.connect("database/siem.db")
cursor = conn.cursor()

# Read all logs
cursor.execute("SELECT * FROM logs")
logs = cursor.fetchall()

print("========== SECURITY ANALYSIS ==========\n")

for log in logs:

    log_id = log[0]
    date = log[1]
    time = log[2]
    level = log[3]
    message = log[4]

    # Rule 1: Error Logs
    if level == "ERROR":

        print("[HIGH] Error Detected")
        print("Time :", time)
        print("Message :", message)
        print()

        cursor.execute("""
        INSERT INTO alerts(time,severity,description)
        VALUES(?,?,?)
        """,(time,"HIGH",message))


    # Rule 2: Failed Login
    if "Failed login" in message:

        print("[ALERT] Brute Force Attempt")
        print("IP :",message.split()[-1])
        print()

        cursor.execute("""
        INSERT INTO alerts(time,severity,description)
        VALUES(?,?,?)
        """,(time,"CRITICAL","Brute Force Attack"))

conn.commit()
conn.close()

print("Alerts Stored Successfully!")