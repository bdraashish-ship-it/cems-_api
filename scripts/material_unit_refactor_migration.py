import pymysql

DB_CONFIG = dict(
    host="localhost",
    port=3306,
    user="root",
    password="",
    db="cems_db",
    charset="utf8mb4",
)

def column_exists(conn, table_name, column_name):
    with conn.cursor() as cur:
        cur.execute("""
            SELECT COUNT(*) FROM information_schema.COLUMNS
            WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s AND COLUMN_NAME = %s
        """, (DB_CONFIG['db'], table_name, column_name))
        (exists,) = cur.fetchone()
        return exists > 0

def run_migration():
    print("=== Material Unit Table Refactor Migration ===")
    try:
        conn = pymysql.connect(**DB_CONFIG)
        print("[OK] Connected to MySQL\n")
    except Exception as e:
        print(f"[FAIL] Connection failed: {e}")
        return

    with conn:
        with conn.cursor() as cur:
            try:
                if not column_exists(conn, "material_units", "is_active"):
                    cur.execute("ALTER TABLE material_units ADD COLUMN is_active TINYINT(1) DEFAULT 1")
                    print("  [OK] Added is_active column.")
                else:
                    print("  [SKIP] is_active column already exists.")

                conn.commit()
                print("\n[DONE] Migration completed successfully!")

            except Exception as e:
                conn.rollback()
                print(f"\n[FAIL] Migration failed: {e}")

if __name__ == "__main__":
    run_migration()
