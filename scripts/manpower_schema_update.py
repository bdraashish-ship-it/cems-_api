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
    # 1. Remove is_manpower from employee_tb
    "ALTER TABLE employee_tb DROP COLUMN IF EXISTS is_manpower",
    
    # 2. Create document_types table
    """
    CREATE TABLE IF NOT EXISTS document_types (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL UNIQUE,
        description TEXT,
        is_active TINYINT(1) DEFAULT 1,
        created_by INT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        last_updated_by INT,
        last_updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    
    # 3. Create manpower_tb table
    """
    CREATE TABLE IF NOT EXISTS manpower_tb (
        id INT AUTO_INCREMENT PRIMARY KEY,
        full_name VARCHAR(200) NOT NULL,
        phone VARCHAR(20),
        email VARCHAR(150),
        gender_id INT,
        designation_id INT,
        address VARCHAR(400),
        profile_photo VARCHAR(500),
        is_active TINYINT(1) DEFAULT 1,
        created_by INT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        last_updated_by INT,
        last_updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        FOREIGN KEY (gender_id) REFERENCES gender_tb(id) ON DELETE SET NULL,
        FOREIGN KEY (designation_id) REFERENCES designations(id) ON DELETE SET NULL
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    
    # 4. Create manpower_documents_tb
    """
    CREATE TABLE IF NOT EXISTS manpower_documents_tb (
        id INT AUTO_INCREMENT PRIMARY KEY,
        manpower_id INT NOT NULL,
        document_type_id INT NOT NULL,
        document_file VARCHAR(500) NOT NULL,
        document_number VARCHAR(100),
        expiry_date DATE,
        is_active TINYINT(1) DEFAULT 1,
        created_by INT,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        last_updated_by INT,
        last_updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        FOREIGN KEY (manpower_id) REFERENCES manpower_tb(id) ON DELETE CASCADE,
        FOREIGN KEY (document_type_id) REFERENCES document_types(id) ON DELETE RESTRICT
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
    """,
    
    # 5. Seed some document types
    "INSERT IGNORE INTO document_types (name, description) VALUES ('Citizenship', 'National Identity Card'), ('Passport', 'International Travel Document'), ('Driving License', 'Vehicle operator license'), ('Contract', 'Employment contract document'), ('Academic Certificate', 'Educational qualifications')"
]

def main():
    print("=== CEMS Manpower and Document Type Schema Update ===")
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
                    print(f"[OK] Executed statement.")
                except Exception as e:
                    print(f"[WARN] Failed to execute statement. Error: {e}")
        conn.commit()
    print("\n[DONE] Schema update completed.")

if __name__ == "__main__":
    main()
