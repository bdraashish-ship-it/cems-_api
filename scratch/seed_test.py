import asyncio
from sqlalchemy import text
from app.core.database import engine
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def setup_test_data():
    async with engine.begin() as conn:
        print("Ensuring test data exists...")
        
        # 1. Ensure a Gender exists
        await conn.execute(text("INSERT IGNORE INTO gender_tb (id, name) VALUES (1, 'Male')"))
        
        # 2. Ensure a Role exists
        await conn.execute(text("INSERT IGNORE INTO role_tb (id, name) VALUES (1, 'Admin')"))
        
        # 3. Create a Test User
        hashed_pw = pwd_context.hash("password123")
        await conn.execute(text(f"""
            INSERT IGNORE INTO software_user_tb 
            (id, first_name, last_name, email, username, password, gender_id, role_id, is_active, has_software_access) 
            VALUES (1, 'Test', 'User', 'test@example.com', 'testuser', '{hashed_pw}', 1, 1, 1, 1)
        """))
        
        # 4. Ensure a Status exists
        await conn.execute(text("INSERT IGNORE INTO status_tb (id, name) VALUES (1, 'Pending'), (2, 'In Progress'), (3, 'Completed')"))
        
        # 5. Ensure a Project Category exists
        await conn.execute(text("INSERT IGNORE INTO project_category_tb (id, name, color) VALUES (1, 'Infrastructure', '#FF5733')"))

        print("Test data setup complete.")

if __name__ == "__main__":
    asyncio.run(setup_test_data())
