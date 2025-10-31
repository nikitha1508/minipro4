import sqlite3

def get_all_results():
    conn = sqlite3.connect("results.db")
    c = conn.cursor()
    c.execute("SELECT test_name, outcome, duration, timestamp FROM results ORDER BY id DESC")
    data = c.fetchall()
    conn.close()
    return data
