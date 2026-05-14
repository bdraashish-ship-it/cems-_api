import asyncio
from sqlalchemy import select
from app.core.database import AsyncSessionLocal
from app.models.user import SoftwareUser
from app.models.gender import Gender
from app.models.role import Role
from app.services.user_service.auth import auth_service

async def check():
    async with AsyncSessionLocal() as db:
        res = await db.execute(select(SoftwareUser).where(SoftwareUser.email == 'admin@cems.com'))
        u = res.scalar_one_or_none()
        if u:
            print(f"User: {u.email}")
            print(f"Hashed in DB: {u.hashed_password}")
            try:
                # The fallback hash I used was: $2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGGa31S.
                # Let's see if the environment can verify it.
                is_valid = auth_service.verify_password("admin123", u.hashed_password)
                print(f"Password 'admin123' valid: {is_valid}")
            except Exception as e:
                print(f"Verification failed with error: {e}")
        else:
            print("User not found")

if __name__ == "__main__":
    asyncio.run(check())
