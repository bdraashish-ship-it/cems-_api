import asyncio
from sqlalchemy import select
from app.core.database import AsyncSessionLocal, engine
from app.models.role import Role
from app.models.gender import Gender
from app.models.user import SoftwareUser
from app.services.user_service.auth import auth_service

async def seed():
    async with AsyncSessionLocal() as db:
        # 1. Seed Roles
        roles = [
            {"name": "Admin", "description": "System Administrator with full access"},
            {"name": "Software User", "description": "Standard software user"},
            {"name": "Employee", "description": "Company employee profile"},
            {"name": "Client", "description": "External client representative"}
        ]
        
        for role_data in roles:
            result = await db.execute(select(Role).where(Role.name == role_data["name"]))
            if not result.scalar_one_or_none():
                db.add(Role(**role_data))
                print(f"Added role: {role_data['name']}")

        # 2. Seed Genders
        genders = ["Male", "Female", "Other"]
        for gender_name in genders:
            result = await db.execute(select(Gender).where(Gender.name == gender_name))
            if not result.scalar_one_or_none():
                db.add(Gender(name=gender_name))
                print(f"Added gender: {gender_name}")

        await db.commit()

        # 3. Create/Update Initial Admin User
        admin_email = "admin@cems.com"
        result = await db.execute(select(SoftwareUser).where(SoftwareUser.email == admin_email))
        u = result.scalar_one_or_none()
        
        # Get Admin Role ID
        result = await db.execute(select(Role).where(Role.name == "Admin"))
        admin_role = result.scalar_one()
        
        # Get Male Gender ID
        result = await db.execute(select(Gender).where(Gender.name == "Male"))
        male_gender = result.scalar_one()

        hashed_password = auth_service.hash_password("admin123")
        
        if not u:
            admin_user = SoftwareUser(
                first_name="System",
                last_name="Admin",
                email=admin_email,
                username="admin",
                hashed_password=hashed_password,
                role_id=admin_role.id,
                gender_id=male_gender.id,
                has_software_access=True,
                is_active=True
            )
            db.add(admin_user)
            print(f"Created initial admin user: {admin_email}")
        else:
            u.hashed_password = hashed_password
            u.is_active = True
            u.has_software_access = True
            print(f"Updated admin user password with new scheme: {admin_email}")
            
        await db.commit()

if __name__ == "__main__":
    asyncio.run(seed())
