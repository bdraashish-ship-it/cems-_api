import asyncio
from app.core.database import AsyncSessionLocal
from sqlalchemy import text

async def check_tables():
    async with AsyncSessionLocal() as session:
        for table in ["status_tb", "employee_tb", "gender_tb", "salutation_tb"]:
            result = await session.execute(text(f"SELECT COUNT(*) FROM {table}"))
            count = result.scalar()
            print(f"Table {table}: {count} rows")

if __name__ == "__main__":
    asyncio.run(check_tables())
