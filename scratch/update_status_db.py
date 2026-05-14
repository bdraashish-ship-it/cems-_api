import sqlite3
import os

db_path = r"c:\Users\Aashishbdr\Desktop\Project\CEMS\Fast API\cems.db"

def update_db():
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Add columns if they don't exist
        columns_to_add = [
            ("created_by", "INTEGER"),
            ("last_updated_by", "INTEGER"),
            ("color_code", "VARCHAR(20)")
        ]
        
        for col_name, col_type in columns_to_add:
            try:
                cursor.execute(f"ALTER TABLE status_tb ADD COLUMN {col_name} {col_type}")
                print(f"Added column {col_name}")
            except sqlite3.OperationalError as e:
                if "duplicate column name" in str(e).lower():
                    print(f"Column {col_name} already exists")
                else:
                    print(f"Error adding {col_name}: {e}")
        
        conn.commit()
        conn.close()
        print("Database update completed.")
    except Exception as e:
        print(f"Failed to update database: {e}")

if __name__ == "__main__":
    update_db()
