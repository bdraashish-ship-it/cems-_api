import asyncio
from app.core.database import AsyncSessionLocal
from sqlalchemy import text

async def check_ids():
    async with AsyncSessionLocal() as session:
        result = await session.execute(text("SELECT id, full_name FROM employee_tb"))
        employees = result.all()
        print("Employees in DB:")
        for emp in employees:
            print(f"ID: {emp.id}, Name: {emp.full_name}")

if __name__ == "__main__":
    asyncio.run(check_ids())
