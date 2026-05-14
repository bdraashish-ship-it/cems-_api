
import asyncio
from sqlalchemy import text
from app.core.database import engine

async def check():
    async with engine.connect() as conn:
        result = await conn.execute(text('DESCRIBE designations'))
        columns = result.fetchall()
        print("Columns in 'designations' table:")
        for col in columns:
            print(col)

if __name__ == "__main__":
    asyncio.run(check())
