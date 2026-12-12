import sqlite3

# Connect to database
conn = sqlite3.connect("database/siem.db")
cursor = conn.cursor()

# Open log file
with open("logs/sample.log", "r") as file:
    logs = file.readlines()

print("Reading Logs...\n")

for log in logs:
    # Remove extra spaces/newline
    log = log.strip()

    # Split into 4 parts
    parts = log.split(" ", 3)

    date = parts[0]
    time = parts[1]
    level = parts[2]
    message = parts[3]

    print("Date    :", date)
    print("Time    :", time)
    print("Level   :", level)
    print("Message :", message)
    print("-" * 40)

    # Store in database
    cursor.execute("""
        INSERT INTO logs(date, time, level, message)
        VALUES (?, ?, ?, ?)
    """, (date, time, level, message))

conn.commit()
conn.close()

print("All logs stored successfully!")