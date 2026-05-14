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
    "ALTER TABLE client_tb ADD COLUMN IF NOT EXISTS citizenship_no VARCHAR(50)",
    "ALTER TABLE client_tb ADD COLUMN IF NOT EXISTS father_name VARCHAR(200)",
    "ALTER TABLE client_tb ADD COLUMN IF NOT EXISTS grandfather_name VARCHAR(200)",
    "ALTER TABLE client_tb ADD COLUMN IF NOT EXISTS gender_id INT",
    "ALTER TABLE client_tb ADD COLUMN IF NOT EXISTS occupation VARCHAR(200)",
    "ALTER TABLE client_tb ADD COLUMN IF NOT EXISTS photo VARCHAR(500)",
    "ALTER TABLE client_tb ADD CONSTRAINT fk_client_gender FOREIGN KEY IF NOT EXISTS (gender_id) REFERENCES gender_tb(id) ON DELETE SET NULL"
]

def main():
    print("=== Fixing Client Table Columns ===")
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
                    print(f"[WARN] Failed to execute: {sql}. Error: {e}")
        conn.commit()
    print("\n[DONE] Client table update completed.")

if __name__ == "__main__":
    main()
