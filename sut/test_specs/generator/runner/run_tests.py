import os, subprocess, sqlite3, json
from datetime import datetime

def run_tests():
    print("⚙️ Running tests...")
    result_file = "results.json"
    subprocess.run(["pytest", "-q", "--tb=short", "--json-report", "--json-report-file", result_file])

    if os.path.exists(result_file):
        with open(result_file) as f:
            data = json.load(f)

        conn = sqlite3.connect("results.db")
        c = conn.cursor()
        c.execute("""CREATE TABLE IF NOT EXISTS results (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        test_name TEXT,
                        outcome TEXT,
                        duration REAL,
                        timestamp TEXT
                    )""")
        for test in data["tests"]:
            c.execute("INSERT INTO results (test_name, outcome, duration, timestamp) VALUES (?, ?, ?, ?)",
                      (test["nodeid"], test["outcome"], test["duration"], datetime.now().isoformat()))
        conn.commit()
        conn.close()
        print("✅ Test results saved in results.db")

if __name__ == "__main__":
    run_tests()
