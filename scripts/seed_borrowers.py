import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_DIR = os.path.join(BASE_DIR, "app")
DB_PATH = os.path.join(APP_DIR, "lending_lab.db")

SAMPLE_BORROWERS = [
    (
        "Amina Tariq (Sample)",
        "SAMPLE-NID-000101",
        "SAMPLE-ACCT-8841001",
        450,
        "On Time (6/6 installments)",
        "Synthetic micro-enterprise working capital loan for local staging tests.",
    ),
    (
        "Bilal Siddiqui (Sample)",
        "SAMPLE-NID-000102",
        "SAMPLE-ACCT-8841002",
        800,
        "On Time (4/8 installments)",
        "Synthetic retail inventory loan record; generated test data only.",
    ),
    (
        "Farah Mahmood (Sample)",
        "SAMPLE-NID-000103",
        "SAMPLE-ACCT-8841003",
        300,
        "1 Payment Late",
        "Synthetic tailoring equipment loan; local lab sample record.",
    ),
    (
        "Kamran Raza (Sample)",
        "SAMPLE-NID-000104",
        "SAMPLE-ACCT-8841004",
        1200,
        "On Time (9/12 installments)",
        "Synthetic seasonal agritech supply loan; non-production test data.",
    ),
    (
        "Nadia Hussain (Sample)",
        "SAMPLE-NID-000105",
        "SAMPLE-ACCT-8841005",
        600,
        "Cleared / Paid Off",
        "Synthetic completed micro-loan record generated for staging verification.",
    ),
    (
        "Tariq Mehmood (Sample)",
        "SAMPLE-NID-000106",
        "SAMPLE-ACCT-8841006",
        550,
        "On Time (3/6 installments)",
        "Synthetic household kiosk loan; sample staging entry.",
    ),
    (
        "Sana Iqbal (Sample)",
        "SAMPLE-NID-000107",
        "SAMPLE-ACCT-8841007",
        950,
        "2 Payments Late",
        "Synthetic livestock feed loan; generated sample record for testing.",
    ),
    (
        "Zainab Farooq (Sample)",
        "SAMPLE-NID-000108",
        "SAMPLE-ACCT-8841008",
        700,
        "On Time (5/10 installments)",
        "Synthetic handicraft workshop loan; local lab dataset only.",
    ),
]


def seed():
    os.makedirs(APP_DIR, exist_ok=True)
    db = sqlite3.connect(DB_PATH)
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            reset_token TEXT
        );

        CREATE TABLE IF NOT EXISTS borrowers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            sample_national_id TEXT NOT NULL,
            sample_bank_account TEXT NOT NULL,
            loan_amount INTEGER NOT NULL,
            repayment_status TEXT NOT NULL,
            notes TEXT NOT NULL
        );
        """
    )

    existing_count = db.execute("SELECT COUNT(*) FROM borrowers").fetchone()[0]
    if existing_count == 0:
        db.executemany(
            """
            INSERT INTO borrowers (
                full_name,
                sample_national_id,
                sample_bank_account,
                loan_amount,
                repayment_status,
                notes
            ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            SAMPLE_BORROWERS,
        )
        db.commit()
        print(f"Inserted {len(SAMPLE_BORROWERS)} synthetic sample borrower records into {DB_PATH}.")
    else:
        print(f"Borrowers table already contains {existing_count} sample records; skipping duplicate insert.")

    total = db.execute("SELECT COUNT(*) FROM borrowers").fetchone()[0]
    print(f"Total borrower rows in lab DB: {total}")
    db.close()


if __name__ == "__main__":
    seed()