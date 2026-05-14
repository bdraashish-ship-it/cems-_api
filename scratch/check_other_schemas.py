
import asyncio
from sqlalchemy import text
from app.core.database import engine

async def check():
    async with engine.connect() as conn:
        for table in ['site_types', 'material_units', 'sites']:
            print(f"--- {table} ---")
            try:
                result = await conn.execute(text(f'DESCRIBE {table}'))
                columns = result.fetchall()
                for col in columns:
                    print(col)
            except Exception as e:
                print(f"Error checking {table}: {e}")

if __name__ == "__main__":
    asyncio.run(check())
