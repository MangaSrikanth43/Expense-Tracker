import sqlite3

conn = sqlite3.connect("expense.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    date TEXT,
    note TEXT
)
""")

conn.commit()
conn.close()

print("Database and table created successfully")
