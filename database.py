import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("database/siem.db")

cursor = conn.cursor()

# Create Logs Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    time TEXT,
    level TEXT,
    message TEXT
)
""")

# Create Alerts Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    time TEXT,
    severity TEXT,
    description TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")