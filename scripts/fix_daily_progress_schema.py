import pymysql
import sys

DB_CONFIG = dict(
    host="localhost",
    port=3306,
    user="root",
    password="",
    db="cems_db",
    charset="utf8mb4",
)

STATEMENTS = [
    # Add site_id to daily_progress_tb
    "ALTER TABLE daily_progress_tb ADD COLUMN IF NOT EXISTS site_id INT",
    # Add foreign key
    "ALTER TABLE daily_progress_tb ADD CONSTRAINT fk_daily_progress_site FOREIGN KEY (site_id) REFERENCES sites(id) ON DELETE SET NULL"
]

def main():
    print("=== Fixing Daily Progress Table Schema ===")
    try:
        conn = pymysql.connect(**DB_CONFIG)
        print("[OK] Connected to database.")
    except Exception as e:
        print(f"[FAIL] Connection failed: {e}")
        sys.exit(1)

    with conn:
        with conn.cursor() as cur:
            for sql in STATEMENTS:
                try:
                    cur.execute(sql)
                    print(f"[OK] Executed: {sql}")
                except Exception as e:
                    if "Duplicate column name" in str(e) or "Duplicate foreign key constraint" in str(e):
                        print(f"[SKIP] {sql} (Already applied)")
                    else:
                        print(f"[WARN] Failed to execute: {sql}. Error: {e}")
        conn.commit()
    print("[DONE] Schema fix completed.")

if __name__ == "__main__":
    main()
