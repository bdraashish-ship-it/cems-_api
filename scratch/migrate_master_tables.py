
import asyncio
from sqlalchemy import text
from app.core.database import engine

async def migrate_master_tables():
    tables = ['designations', 'site_types', 'material_units', 'sites']
    
    async with engine.connect() as conn:
        for table in tables:
            print(f"Migrating table: {table}")
            try:
                # 1. Rename updated_at to last_updated_at if it exists
                # We check columns first
                result = await conn.execute(text(f"DESCRIBE {table}"))
                cols = [row[0] for row in result.fetchall()]
                
                if 'updated_at' in cols and 'last_updated_at' not in cols:
                    print(f"  - Renaming updated_at to last_updated_at in {table}")
                    await conn.execute(text(f"ALTER TABLE {table} CHANGE COLUMN updated_at last_updated_at DATETIME NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"))
                
                # 2. Add created_by if missing
                if 'created_by' not in cols:
                    print(f"  - Adding created_by to {table}")
                    await conn.execute(text(f"ALTER TABLE {table} ADD COLUMN created_by INT NULL"))
                
                # 3. Add last_updated_by if missing
                if 'last_updated_by' not in cols:
                    print(f"  - Adding last_updated_by to {table}")
                    await conn.execute(text(f"ALTER TABLE {table} ADD COLUMN last_updated_by INT NULL"))
                
                # 4. Ensure created_at has a default if it exists
                if 'created_at' in cols:
                    print(f"  - Ensuring created_at default in {table}")
                    await conn.execute(text(f"ALTER TABLE {table} MODIFY COLUMN created_at DATETIME NULL DEFAULT CURRENT_TIMESTAMP"))

                print(f"  - [SUCCESS] {table} migrated.")
                await conn.commit()
            except Exception as e:
                print(f"  - [FAILED] Error migrating {table}: {e}")
                await conn.rollback()

if __name__ == "__main__":
    asyncio.run(migrate_master_tables())
