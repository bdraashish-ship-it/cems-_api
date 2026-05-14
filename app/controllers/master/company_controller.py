from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.company import Company
from app.schemas.request.company_req_dto import CompanyUpdateDTO
from app.schemas.response.company_res_dto import CompanyResponseDTO
from app.services.base_service import BaseCRUDService

company_service = BaseCRUDService(Company, CompanyResponseDTO)

async def get_company_controller(db: AsyncSession):
    result = await db.execute(select(Company).limit(1))
    company = result.scalars().first()
    
    if not company:
        return {
            "success": False,
            "status": 404,
            "message": "Company configuration not found",
            "totalcount": 0,
            "data": None
        }
        
    return {
        "success": True,
        "status": 200,
        "message": "Company configuration fetched successfully",
        "totalcount": 1,
        "data": CompanyResponseDTO.model_validate(company)
    }

async def update_company_controller(db: AsyncSession, company_in: CompanyUpdateDTO):
    result = await db.execute(select(Company).limit(1))
    company = result.scalars().first()
    
    if not company:
        return {
            "success": False,
            "message": "Company configuration not found",
            "data": None
        }
    
    return await company_service.update(db, company.id, company_in, updated_by=None)
