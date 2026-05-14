import sqlite3
db_path = r"c:\Users\Aashishbdr\Desktop\Project\CEMS\Fast API\cems.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print(cursor.fetchall())
conn.close()
