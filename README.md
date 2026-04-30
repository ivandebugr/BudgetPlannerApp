# Budget Planner

A self-hosted personal finance dashboard built with Flask and SQLite.
Tracks paychecks, obligations, credit card cycles, and categorizes
spending from bank CSV exports.

## Features

- **Dashboard** — At-a-glance stats: balance, next paycheck, total owed,
  monthly income. Includes spending-by-category and 6-month trend charts.
- **Obligations Tracker** — Database-backed list of debts with due dates,
  priority badges (Urgent / Soon / Flexible), and paid/unpaid toggles.
- **Paycheck Planner** — Forward-looking timeline that maps each paycheck
  to the bills it will cover, with running balance and rollover warnings.
- **Bank CSV Importer** — Drop a CSV into `uploads/` and the categorizer
  auto-maps merchant names to spending categories (gas, groceries, fast
  food, subscriptions, etc.) while ignoring transfers and payroll.

## Tech Stack

- **Backend:** Python, Flask, SQLite, pandas
- **Frontend:** HTML / Jinja2, CSS (custom dark theme), vanilla JavaScript,
  Chart.js

No build step, no npm — just Python and a browser.

## Getting Started

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Seed the database with sample obligations
python seed_obligations.py

# 3. Run the server
python app.py

# 4. Open in your browser
# → http://localhost:5000
```

## Customizing

The repo ships with **sample data** so the dashboard works out of the box.
To make it your own:

| What | Where |
|------|-------|
| Your obligations | `seed_obligations.py` |
| Paycheck schedule | `paychecks` list in `app.py` (`/api/paycheck_plan`) |
| Spending targets | `targets` in `static/charts.js` |
| Merchant categories | `categorize.py` |
| Starting balance | `starting_balance` in `app.py` |

## CSV Format

Drop your bank export at `uploads/export.csv`. The importer expects
columns named `Description` (or `Memo`/`Name`), `Amount` (or `Debit`),
and `Date` (or `Posting Date`) — case-insensitive.

## Project Structure

```
.
├── app.py              # Flask routes + DB setup
├── categorize.py       # Merchant → category mapping
├── seed_obligations.py # One-off DB seeder
├── requirements.txt
├── templates/          # Jinja2 templates
│   ├── index.html
│   ├── obligations.html
│   └── paycheck.html
├── static/
│   ├── style.css       # Dark theme
│   └── charts.js       # Chart.js config
└── uploads/            # Drop bank CSVs here
```

## License

MIT
# BudgetPlannerApp
