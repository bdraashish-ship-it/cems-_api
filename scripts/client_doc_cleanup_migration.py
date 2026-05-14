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
    print("=== Client Document Column Cleanup Migration ===")
    try:
        conn = pymysql.connect(**DB_CONFIG)
        print("[OK] Connected to MySQL\n")
    except Exception as e:
        print(f"[FAIL] Connection failed: {e}")
        return

    with conn:
        with conn.cursor() as cur:
            try:
                # Remove redundant document columns from client_tb
                columns_to_remove = [
                    "document_type_id",
                    "document_number",
                    "document_file"
                ]
                
                print("Step 1: Removing redundant document columns from client_tb...")
                for col in columns_to_remove:
                    if column_exists(conn, "client_tb", col):
                        # For foreign keys, we might need to drop the constraint first if we added it
                        if col == "document_type_id":
                            try:
                                cur.execute("ALTER TABLE client_tb DROP FOREIGN KEY fk_client_doc_type_main")
                                print("  [OK] Dropped foreign key constraint: fk_client_doc_type_main")
                            except:
                                pass
                        
                        cur.execute(f"ALTER TABLE client_tb DROP COLUMN {col}")
                        print(f"  [OK] Dropped column: {col}")
                    else:
                        print(f"  [SKIP] Column does not exist: {col}")

                conn.commit()
                print("\n[DONE] Client table updated successfully!")

            except Exception as e:
                conn.rollback()
                print(f"\n[FAIL] Migration failed: {e}")

if __name__ == "__main__":
    run_migration()
