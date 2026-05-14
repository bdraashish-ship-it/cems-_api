import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

def check_db():
    try:
        conn = pymysql.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "cems_db"),
            port=int(os.getenv("DB_PORT", 3306))
        )
        with conn.cursor() as cursor:
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            print("Tables in database:")
            for t in tables:
                print(t[0])
                
            cursor.execute("DESC role_tb")
            role_cols = cursor.fetchall()
            print("\nColumns in role_tb:")
            for c in role_cols:
                print(c[0])
                
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_db()
