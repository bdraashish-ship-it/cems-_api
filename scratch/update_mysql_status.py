import asyncio
import os
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine
from dotenv import load_dotenv

load_dotenv()

DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME", "cems_db")

DATABASE_URL = f"mysql+aiomysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

async def update_mysql_schema():
    engine = create_async_engine(DATABASE_URL)
    async with engine.begin() as conn:
        try:
            # Check if columns exist
            result = await conn.execute(text("SHOW COLUMNS FROM status_tb LIKE 'created_by'"))
            if not result.fetchone():
                await conn.execute(text("ALTER TABLE status_tb ADD COLUMN created_by INT NULL"))
                print("Added created_by column")
            
            result = await conn.execute(text("SHOW COLUMNS FROM status_tb LIKE 'last_updated_by'"))
            if not result.fetchone():
                await conn.execute(text("ALTER TABLE status_tb ADD COLUMN last_updated_by INT NULL"))
                print("Added last_updated_by column")
                
            result = await conn.execute(text("SHOW COLUMNS FROM status_tb LIKE 'color_code'"))
            if not result.fetchone():
                await conn.execute(text("ALTER TABLE status_tb ADD COLUMN color_code VARCHAR(20) NULL DEFAULT '#6366f1'"))
                print("Added color_code column")
                
            print("MySQL schema update completed successfully.")
        except Exception as e:
            print(f"Error updating MySQL schema: {e}")
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(update_mysql_schema())
