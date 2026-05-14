
import asyncio
from sqlalchemy import select
from app.core.database import AsyncSessionLocal
from app.models.designation import Designation

async def test_fetch():
    async with AsyncSessionLocal() as db:
        try:
            result = await db.execute(select(Designation).order_by(Designation.last_updated_at.desc()))
            rows = result.scalars().all()
            print(f"Fetched {len(rows)} designations.")
            for row in rows:
                print(f"ID: {row.id}, Name: {row.name}, Updated At: {row.last_updated_at}")
        except Exception as e:
            print(f"Error fetching designations: {e}")

if __name__ == "__main__":
    asyncio.run(test_fetch())
