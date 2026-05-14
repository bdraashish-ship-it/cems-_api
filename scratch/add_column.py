import asyncio
from app.core.database import engine
from sqlalchemy import text

async def add_column():
    async with engine.begin() as conn:
        try:
            await conn.execute(text("ALTER TABLE project_member_tb ADD COLUMN is_leader TINYINT(1) DEFAULT 0 AFTER role_in_project"))
            print("Successfully added is_leader column")
        except Exception as e:
            print(f"Error adding column: {e}")

if __name__ == "__main__":
    asyncio.run(add_column())
