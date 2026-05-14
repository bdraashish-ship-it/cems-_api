import asyncio
from sqlalchemy import select
from app.core.database import AsyncSessionLocal
from app.models.user import SoftwareUser
from app.models.gender import Gender
from app.models.role import Role

async def check():
    async with AsyncSessionLocal() as db:
        res = await db.execute(select(SoftwareUser).where(SoftwareUser.email == 'admin@cems.com'))
        u = res.scalar_one_or_none()
        if u:
            h = u.hashed_password
            print(f"Hash: {h}")
            print(f"Hex: {h.encode('utf-8').hex()}")
            print(f"Length: {len(h)}")
        else:
            print("User not found")

if __name__ == "__main__":
    asyncio.run(check())
