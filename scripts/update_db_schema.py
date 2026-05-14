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
    # 1. Update employee_tb
    "ALTER TABLE employee_tb ADD COLUMN IF NOT EXISTS employee_code VARCHAR(50) UNIQUE",
    "ALTER TABLE employee_tb ADD COLUMN IF NOT EXISTS blood_group VARCHAR(10)",
    "ALTER TABLE employee_tb ADD COLUMN IF NOT EXISTS emergency_contact_name VARCHAR(200)",
    "ALTER TABLE employee_tb ADD COLUMN IF NOT EXISTS emergency_contact_phone VARCHAR(20)",
    "ALTER TABLE employee_tb ADD COLUMN IF NOT EXISTS is_manpower TINYINT(1) DEFAULT 0",
    
    # 2. Update client_tb
    "ALTER TABLE client_tb ADD COLUMN IF NOT EXISTS pan_vat_number VARCHAR(50)",
    "ALTER TABLE client_tb ADD COLUMN IF NOT EXISTS website VARCHAR(200)",
    
    # 3. Update project_member_tb
    "ALTER TABLE project_member_tb ADD COLUMN IF NOT EXISTS is_leader TINYINT(1) DEFAULT 0",
    
    # 4. Create site_types
    """
    CREATE TABLE IF NOT EXISTS site_types (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL UNIQUE,
        description TEXT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    
    # 5. Create sites
    """
    CREATE TABLE IF NOT EXISTS sites (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(200) NOT NULL,
        description TEXT,
        site_type_id INT,
        project_id INT,
        supervisor_id INT,
        status VARCHAR(50) DEFAULT 'active',
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        FOREIGN KEY (site_type_id) REFERENCES site_types(id) ON DELETE SET NULL,
        FOREIGN KEY (project_id) REFERENCES project_tb(id) ON DELETE SET NULL,
        FOREIGN KEY (supervisor_id) REFERENCES employee_tb(id) ON DELETE SET NULL
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    
    # 6. Create material_units
    """
    CREATE TABLE IF NOT EXISTS material_units (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(50) NOT NULL UNIQUE,
        symbol VARCHAR(10),
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,

    # 7. Seed material units
    "INSERT IGNORE INTO material_units (name, symbol) VALUES ('Kilogram', 'kg'), ('Ton', 'ton'), ('Metric Ton', 'MT'), ('Cubic Meter', 'm3'), ('Bag', 'bag'), ('Number', 'nos'), ('Liter', 'L')",
    
    # 8. Seed site types
    "INSERT IGNORE INTO site_types (name, description) VALUES ('Construction Site', 'Main construction area'), ('Storage Yard', 'Area for material storage'), ('Office Site', 'Temporary site office'), ('Fabrication Yard', 'Area for pre-fabrication works')"
]

def main():
    print("=== CEMS Database Schema Update Phase 2 ===")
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
                    print(f"[WARN] Failed to execute: {sql[:50]}... Error: {e}")
        conn.commit()
    print("\n[DONE] Schema update completed.")

if __name__ == "__main__":
    main()
