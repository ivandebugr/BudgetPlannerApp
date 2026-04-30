import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "finance.db")


def create_tables(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS obligations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            amount REAL NOT NULL,
            due_date TEXT,
            paid INTEGER DEFAULT 0
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS cc_charges (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            description TEXT,
            amount REAL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT
        )
    """)
    conn.commit()


def seed(conn):
    # Clear existing obligations to avoid duplicates
    conn.execute("DELETE FROM obligations")
    conn.commit()

    # Sample obligations — replace these with your own when you fork the project
    obligations = [
        ("Tuition Deposit", 300.00, "2026-06-01", 0),
        ("Personal Loan A", 200.00, "Flexible", 0),
        ("Personal Loan B", 400.00, "Flexible", 0),
        ("Annual Membership", 500.00, "2026-07-31", 0),
        ("Subscription Renewal", 60.00, "Soon", 0),
    ]

    conn.executemany(
        "INSERT INTO obligations (name, amount, due_date, paid) VALUES (?, ?, ?, ?)",
        obligations,
    )
    conn.commit()
    print(f"Seeded {len(obligations)} obligations into {DB_PATH}")


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    create_tables(conn)
    seed(conn)
    conn.close()
