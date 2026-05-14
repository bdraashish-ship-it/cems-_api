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
    print("=== Software User Table Migration ===")
    try:
        conn = pymysql.connect(**DB_CONFIG)
        print("[OK] Connected to MySQL\n")
    except Exception as e:
        print(f"[FAIL] Connection failed: {e}")
        return

    with conn:
        with conn.cursor() as cur:
            try:
                # 1. Create software_user_documents_tb
                print("Step 1: Creating software_user_documents_tb...")
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS software_user_documents_tb (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        user_id INT NOT NULL,
                        document_type_id INT NOT NULL,
                        document_file VARCHAR(500) NOT NULL,
                        document_number VARCHAR(100),
                        is_active TINYINT(1) DEFAULT 1,
                        created_by INT,
                        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                        last_updated_by INT,
                        last_updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                        CONSTRAINT fk_user_doc_user FOREIGN KEY (user_id) REFERENCES software_user_tb(id) ON DELETE CASCADE,
                        CONSTRAINT fk_user_doc_type FOREIGN KEY (document_type_id) REFERENCES document_types(id)
                    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
                """)
                print("  [OK] Table created or already exists.")

                # 2. Add columns to software_user_tb
                print("\nStep 2: Adding columns to software_user_tb...")
                
                if not column_exists(conn, "software_user_tb", "document_type_id"):
                    cur.execute("ALTER TABLE software_user_tb ADD COLUMN document_type_id INT")
                    cur.execute("ALTER TABLE software_user_tb ADD CONSTRAINT fk_user_doc_type_main FOREIGN KEY (document_type_id) REFERENCES document_types(id)")
                    print("  [OK] Added document_type_id column.")
                else:
                    print("  [SKIP] document_type_id already exists.")

                if not column_exists(conn, "software_user_tb", "document_number"):
                    cur.execute("ALTER TABLE software_user_tb ADD COLUMN document_number VARCHAR(100)")
                    print("  [OK] Added document_number column.")
                else:
                    print("  [SKIP] document_number already exists.")

                conn.commit()
                print("\n[DONE] Migration completed successfully!")

            except Exception as e:
                conn.rollback()
                print(f"\n[FAIL] Migration failed: {e}")

if __name__ == "__main__":
    run_migration()
