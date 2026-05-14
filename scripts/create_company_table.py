import pymysql

DB_CONFIG = dict(
    host="localhost",
    port=3306,
    user="root",
    password="",
    db="cems_db",
    charset="utf8mb4",
)

def run_migration():
    print("=== Create Company Table Migration ===")
    try:
        conn = pymysql.connect(**DB_CONFIG)
        print("[OK] Connected to MySQL\n")
    except Exception as e:
        print(f"[FAIL] Connection failed: {e}")
        return

    with conn:
        with conn.cursor() as cur:
            try:
                # Create company_tb
                create_table_query = """
                CREATE TABLE IF NOT EXISTS company_tb (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(200) NOT NULL,
                    code VARCHAR(50) UNIQUE,
                    email VARCHAR(200),
                    contact_address VARCHAR(400),
                    phone VARCHAR(20),
                    website VARCHAR(200),
                    logo VARCHAR(500),
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    last_updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
                """
                cur.execute(create_table_query)
                print("  [OK] Table company_tb created or already exists.")

                # Seed initial data if table is empty
                cur.execute("SELECT COUNT(*) FROM company_tb")
                (count,) = cur.fetchone()
                if count == 0:
                    cur.execute("""
                        INSERT INTO company_tb (name, code, email) 
                        VALUES (%s, %s, %s)
                    """, ("Default Company", "DEF", "info@example.com"))
                    print("  [OK] Seeded initial company data.")

                conn.commit()
                print("\n[DONE] Migration completed successfully!")

            except Exception as e:
                conn.rollback()
                print(f"\n[FAIL] Migration failed: {e}")

if __name__ == "__main__":
    run_migration()
