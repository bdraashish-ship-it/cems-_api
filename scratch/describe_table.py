import asyncio
from app.core.database import engine
from sqlalchemy import text

async def describe_table():
    async with engine.connect() as conn:
        result = await conn.execute(text("DESCRIBE project_members_tb"))
        for row in result.all():
            print(row)

if __name__ == "__main__":
    asyncio.run(describe_table())
