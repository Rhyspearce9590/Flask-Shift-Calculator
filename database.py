import sqlite3

DB_NAME = "shifts.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
                CREATE TABLE IF NOT EXISTS shift_entries (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    hourly_rate REAL NOT NULL,
                    gross_hours REAL NOT NULL,
                    unpaid_breaks REAL NOT NULL,
                    shift_allowance REAL NOT NULL,
                    net_hours REAL NOT NULL,
                    regular_pay REAL NOT NULL,
                    overtime_pay REAL NOT NULL,
                    total_pay REAL NOT NULL
                )
        """)

def save_shift_entry(
        hourly_rate,
        gross_hours,
        unpaid_breaks,
        shift_allowance,
        net_hours,
        regular_pay,
        overtime_pay,
        total_pay,
):
    with get_connection() as conn:
        conn.execute(
            """
                INSERT INTO shift_entries (
                    hourly_rate, gross_hours, unpaid_breaks, shift_allowance,
                    net_hours, regular_pay, overtime_pay, total_pay,
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                hourly_rate,
                gross_hours,
                unpaid_breaks,
                shift_allowance,
                net_hours,
                regular_pay,
                overtime_pay,
                total_pay,
            ),
        )

def get_all_shift_entries():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM shift_entries ORDER BY id DESC"
        ).fetchall()
    return rows