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
    # 1. Create designations table
    """
    CREATE TABLE IF NOT EXISTS designations (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL UNIQUE,
        description TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    
    # 2. Add designation_id to employee_tb if not exists
    "ALTER TABLE employee_tb ADD COLUMN IF NOT EXISTS designation_id INT",
    
    # 3. Add foreign key for designation_id
    "ALTER TABLE employee_tb ADD CONSTRAINT fk_employee_designation FOREIGN KEY (designation_id) REFERENCES designations(id) ON DELETE SET NULL",
    
    # 4. Seed initial designations
    "INSERT IGNORE INTO designations (name, description) VALUES ('Project Manager', 'Oversees entire projects'), ('Site Engineer', 'Manages day-to-day site operations'), ('Civil Engineer', 'Structural and design specialist'), ('Quantity Surveyor', 'Estimates material costs'), ('Safety Officer', 'Ensures site safety compliance'), ('HR Manager', 'Handles personnel'), ('Accountant', 'Manages project finances')",
    
    # 5. Migrate existing string designations to IDs (simple heuristic)
    """
    UPDATE employee_tb e 
    JOIN designations d ON e.designation = d.name 
    SET e.designation_id = d.id 
    WHERE e.designation_id IS NULL
    """
]

def main():
    print("=== CEMS Database Schema Update Phase 3 (Designations) ===")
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
                    print(f"[OK] Executed: {sql[:50]}...")
                except Exception as e:
                    # Ignore error if constraint already exists
                    if "Duplicate key name" in str(e) or "already exists" in str(e).lower() or "Duplicate foreign key constraint" in str(e):
                        print(f"[SKIP] {sql[:50]}... (Already exists)")
                    else:
                        print(f"[WARN] Failed to execute: {sql[:50]}... Error: {e}")
        conn.commit()
    print("\n[DONE] Schema update completed.")

if __name__ == "__main__":
    main()
