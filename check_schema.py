import sqlite3
import traceback

try:
    conn = sqlite3.connect('instance/sharecare.db')
    cursor = conn.cursor()
    cursor.execute("SELECT type, name, sql FROM sqlite_master WHERE type='table'")
    for row in cursor.fetchall():
        print(f"Table: {row[1]}\n{row[2]}\n")
except Exception as e:
    traceback.print_exc()
