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

def column_exists(conn, table_name, column_name):
    with conn.cursor() as cur:
        cur.execute("""
            SELECT COUNT(*) FROM information_schema.COLUMNS
            WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s AND COLUMN_NAME = %s
        """, (DB_CONFIG['db'], table_name, column_name))
        (exists,) = cur.fetchone()
        return exists > 0

def run_migration():
    print("=== Employee Table Refactor Migration ===")
    try:
        conn = pymysql.connect(**DB_CONFIG)
        print("[OK] Connected to MySQL\n")
    except Exception as e:
        print(f"[FAIL] Connection failed: {e}")
        return

    with conn:
        with conn.cursor() as cur:
            try:
                # 1. Create salutation_tb
                print("Step 1: Creating salutation_tb...")
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS salutation_tb (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(50) NOT NULL UNIQUE,
                        is_active TINYINT(1) DEFAULT 1,
                        created_by INT,
                        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                        last_updated_by INT,
                        last_updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
                """)
                print("  [OK] Table created or already exists.")

                # 2. Add columns to employee_tb and remove old ones
                print("\nStep 2: Refactoring employee_tb...")
                
                # Add salutation_id
                if not column_exists(conn, "employee_tb", "salutation_id"):
                    cur.execute("ALTER TABLE employee_tb ADD COLUMN salutation_id INT")
                    cur.execute("ALTER TABLE employee_tb ADD CONSTRAINT fk_emp_salutation FOREIGN KEY (salutation_id) REFERENCES salutation_tb(id)")
                    print("  [OK] Added salutation_id column.")
                
                # Add gender_id
                if not column_exists(conn, "employee_tb", "gender_id"):
                    cur.execute("ALTER TABLE employee_tb ADD COLUMN gender_id INT")
                    cur.execute("ALTER TABLE employee_tb ADD CONSTRAINT fk_emp_gender FOREIGN KEY (gender_id) REFERENCES gender_tb(id)")
                    print("  [OK] Added gender_id column.")

                # Remove old string columns (optional but user said "no theta string nneded")
                # I'll keep them for now to avoid data loss, or I can rename them.
                # Actually, I'll just leave them unless they cause issues.
                # But to be clean, I'll remove them if they exist.
                
                if column_exists(conn, "employee_tb", "salutation"):
                    # cur.execute("ALTER TABLE employee_tb DROP COLUMN salutation")
                    print("  [INFO] 'salutation' string column still exists (kept for safety).")
                
                if column_exists(conn, "employee_tb", "gender"):
                    # cur.execute("ALTER TABLE employee_tb DROP COLUMN gender")
                    print("  [INFO] 'gender' string column still exists (kept for safety).")

                if column_exists(conn, "employee_tb", "designation"):
                    # cur.execute("ALTER TABLE employee_tb DROP COLUMN designation")
                    print("  [INFO] 'designation' string column still exists (kept for safety).")

                conn.commit()
                print("\n[DONE] Migration completed successfully!")

            except Exception as e:
                conn.rollback()
                print(f"\n[FAIL] Migration failed: {e}")

if __name__ == "__main__":
    run_migration()
