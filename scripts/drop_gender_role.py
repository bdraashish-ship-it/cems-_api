import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app.core.config import settings
import pymysql

try:
    conn = pymysql.connect(
        host=settings.DB_HOST,
        user=settings.DB_USER,
        password=settings.DB_PASSWORD,
        db=settings.DB_NAME,
        port=settings.DB_PORT,
        charset='utf8mb4'
    )
    cur = conn.cursor()
    for t in ('fk_software_user_tb_role_id', 'fk_software_user_tb_gender_id'):
        try:
            cur.execute(f"ALTER TABLE software_user_tb DROP FOREIGN KEY {t}")
        except Exception:
            pass

    for t in ('software_user_tb',):
        pass

    for t in ('role_tb','gender_tb'):
        cur.execute(f"DROP TABLE IF EXISTS {t}")
        print(f"Dropped table if existed: {t}")

    # Remove gender_id column if exists
    try:
        cur.execute("ALTER TABLE software_user_tb DROP COLUMN IF EXISTS gender_id")
        print('Dropped column gender_id if existed')
    except Exception:
        # MySQL older versions don't support DROP COLUMN IF EXISTS; do a safe check
        try:
            cur.execute("SELECT gender_id FROM software_user_tb LIMIT 1")
            cur.execute("ALTER TABLE software_user_tb DROP COLUMN gender_id")
            print('Dropped column gender_id')
        except Exception:
            print('gender_id column not present or could not be dropped')

    conn.commit()
    cur.close()
    conn.close()
    print('Cleanup complete')
except Exception as e:
    print('Failed:', e)
    sys.exit(1)
