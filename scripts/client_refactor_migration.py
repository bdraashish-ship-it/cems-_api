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
    print("=== Client Table Refactor Migration ===")
    try:
        conn = pymysql.connect(**DB_CONFIG)
        print("[OK] Connected to MySQL\n")
    except Exception as e:
        print(f"[FAIL] Connection failed: {e}")
        return

    with conn:
        with conn.cursor() as cur:
            try:
                # 1. Create country_tb
                print("Step 1: Creating country_tb...")
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS country_tb (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        name VARCHAR(100) NOT NULL UNIQUE,
                        code VARCHAR(10) UNIQUE,
                        is_active TINYINT(1) DEFAULT 1,
                        created_by INT,
                        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                        last_updated_by INT,
                        last_updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
                """)
                print("  [OK] Table created or already exists.")

                # 2. Create client_documents_tb
                print("\nStep 2: Creating client_documents_tb...")
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS client_documents_tb (
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        client_id INT NOT NULL,
                        document_type_id INT NOT NULL,
                        document_file VARCHAR(500) NOT NULL,
                        document_number VARCHAR(100),
                        is_active TINYINT(1) DEFAULT 1,
                        created_by INT,
                        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                        last_updated_by INT,
                        last_updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                        CONSTRAINT fk_client_doc_client FOREIGN KEY (client_id) REFERENCES client_tb(id) ON DELETE CASCADE,
                        CONSTRAINT fk_client_doc_type FOREIGN KEY (document_type_id) REFERENCES document_types(id)
                    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
                """)
                print("  [OK] Table created or already exists.")

                # 3. Refactor client_tb
                print("\nStep 3: Refactoring client_tb...")
                
                if not column_exists(conn, "client_tb", "salutation_id"):
                    cur.execute("ALTER TABLE client_tb ADD COLUMN salutation_id INT")
                    cur.execute("ALTER TABLE client_tb ADD CONSTRAINT fk_client_salutation FOREIGN KEY (salutation_id) REFERENCES salutation_tb(id)")
                    print("  [OK] Added salutation_id.")
                
                if not column_exists(conn, "client_tb", "country_id"):
                    cur.execute("ALTER TABLE client_tb ADD COLUMN country_id INT")
                    cur.execute("ALTER TABLE client_tb ADD CONSTRAINT fk_client_country FOREIGN KEY (country_id) REFERENCES country_tb(id)")
                    print("  [OK] Added country_id.")

                if not column_exists(conn, "client_tb", "document_type_id"):
                    cur.execute("ALTER TABLE client_tb ADD COLUMN document_type_id INT")
                    cur.execute("ALTER TABLE client_tb ADD CONSTRAINT fk_client_doc_type_main FOREIGN KEY (document_type_id) REFERENCES document_types(id)")
                    print("  [OK] Added document_type_id.")

                if not column_exists(conn, "client_tb", "document_number"):
                    cur.execute("ALTER TABLE client_tb ADD COLUMN document_number VARCHAR(100)")
                    print("  [OK] Added document_number.")

                if not column_exists(conn, "client_tb", "document_file"):
                    cur.execute("ALTER TABLE client_tb ADD COLUMN document_file VARCHAR(500)")
                    print("  [OK] Added document_file.")

                conn.commit()
                print("\n[DONE] Migration completed successfully!")

            except Exception as e:
                conn.rollback()
                print(f"\n[FAIL] Migration failed: {e}")

if __name__ == "__main__":
    run_migration()
