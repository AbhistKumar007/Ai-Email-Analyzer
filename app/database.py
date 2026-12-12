
import sqlite3
import json
from pathlib import Path


# Database location
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)

DB_PATH = DATA_DIR / "emails.db"


# Create database and table
def init_db():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emails (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            sender TEXT,
            subject TEXT,
            body TEXT,

            category TEXT,

            risk_score INTEGER,
            risk_level TEXT,

            links TEXT,
            reasons TEXT,

            received_date TEXT
        )
    """)

    conn.commit()
    conn.close()

    print("Database initialized successfully!")


# Save email information
def save_email(email, category, phishing_result):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO emails (
            sender,
            subject,
            body,
            category,
            risk_score,
            risk_level,
            links,
            reasons,
            received_date
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        email.get("sender", "Unknown"),
        email.get("subject", "No Subject"),
        email.get("body", ""),
        category,
        phishing_result.get("risk_score", 0),
        phishing_result.get("risk_level", "Low"),
        json.dumps(phishing_result.get("links_found", [])),
        json.dumps(phishing_result.get("reasons", [])),
        email.get("date", "Unknown")

    ))

    conn.commit()
    conn.close()

    print("Email saved successfully!")


# Get all saved emails
def get_all_emails():

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM emails ORDER BY id DESC")

    rows = cursor.fetchall()

    emails = [dict(row) for row in rows]

    conn.close()

    return emails
