import os
import sqlite3
from datetime import datetime

import pandas as pd
from flask import Flask, g, jsonify, render_template

from categorize import categorize

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "finance.db")
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    conn = sqlite3.connect(DB_PATH)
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
    conn.close()


@app.route("/")
def index():
    return render_template("index.html", now=datetime.now())


@app.route("/obligations")
def obligations_page():
    return render_template("obligations.html", now=datetime.now())


@app.route("/paycheck")
def paycheck_page():
    return render_template("paycheck.html", now=datetime.now())


@app.route("/api/spending")
def api_spending():
    csv_path = os.path.join(UPLOAD_DIR, "export.csv")
    if not os.path.exists(csv_path):
        return jsonify({"categories": {}, "total": 0, "by_month": {}})

    df = pd.read_csv(csv_path)

    # Normalize column names to handle common bank CSV formats
    cols = {c.strip().lower(): c for c in df.columns}
    desc_col = cols.get("description", cols.get("memo", cols.get("name", None)))
    amt_col = cols.get("amount", cols.get("debit", None))
    date_col = cols.get("date", cols.get("posting date", None))

    if desc_col is None or amt_col is None:
        return jsonify({"error": "CSV must have Description and Amount columns"}), 400

    categories = {}
    by_month = {}
    total = 0.0

    for _, row in df.iterrows():
        cat = categorize(str(row[desc_col]))
        if cat == "_SKIP":
            continue

        amount = abs(float(row[amt_col]))
        categories[cat] = round(categories.get(cat, 0) + amount, 2)
        total = round(total + amount, 2)

        if date_col and date_col in row.index:
            try:
                month_key = pd.to_datetime(row[date_col]).strftime("%Y-%m")
                by_month[month_key] = round(by_month.get(month_key, 0) + amount, 2)
            except (ValueError, TypeError):
                pass

    return jsonify({"categories": categories, "total": total, "by_month": dict(sorted(by_month.items()))})


@app.route("/api/obligations")
def api_obligations():
    db = get_db()
    rows = db.execute(
        "SELECT * FROM obligations ORDER BY paid ASC, "
        "CASE WHEN due_date GLOB '[0-9]*' THEN due_date ELSE '9999-12-31' END ASC"
    ).fetchall()
    return jsonify([dict(r) for r in rows])


@app.route("/api/obligations/<int:oid>/toggle", methods=["POST"])
def toggle_obligation(oid):
    db = get_db()
    row = db.execute("SELECT paid FROM obligations WHERE id = ?", (oid,)).fetchone()
    if row is None:
        return jsonify({"error": "Not found"}), 404
    new_val = 0 if row["paid"] else 1
    db.execute("UPDATE obligations SET paid = ? WHERE id = ?", (new_val, oid))
    db.commit()
    return jsonify({"id": oid, "paid": new_val})


@app.route("/api/cc_balance")
def api_cc_balance():
    period_spend = 125.00
    return jsonify({
        "balance": period_spend,
        "limit": 500,
        "period_spend": period_spend,
    })


@app.route("/api/paycheck_plan")
def api_paycheck_plan():
    paychecks = [
        {
            "date": "2026-05-05",
            "gross": 750.00,
            "payments": ["CC payoff ~$125", "Subscription $30"],
            "notes": "",
        },
        {
            "date": "2026-05-20",
            "gross": 750.00,
            "payments": ["CC payoff ~$125", "Personal Loan A $200"],
            "notes": "",
        },
        {
            "date": "2026-06-05",
            "gross": 800.00,
            "payments": ["CC payoff ~$125", "Tuition Deposit $300"],
            "notes": "Tuition deposit due June 1 — pay from this check",
        },
        {
            "date": "2026-06-20",
            "gross": 800.00,
            "payments": ["CC payoff ~$125", "Annual Membership $500"],
            "notes": "Membership due July 31 — tight, may need rollover",
        },
        {
            "date": "2026-07-05",
            "gross": 800.00,
            "payments": ["CC payoff ~$125", "Personal Loan B $400"],
            "notes": "",
        },
    ]

    return jsonify({
        "starting_balance": 300.00,
        "paychecks": paychecks,
    })


init_db()

if __name__ == "__main__":
    app.run(debug=True)
