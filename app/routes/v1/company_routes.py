from fastapi import APIRouter, Depends, Form, File, UploadFile, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.schemas.request.company_req_dto import CompanyUpdateDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.controllers.master.company_controller import get_company_controller, update_company_controller
from app.core.file_utils import save_uploaded_file

router = APIRouter()

@router.get("", response_model=BaseResponseDTO, summary="Get company configuration")
async def get_company(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await get_company_controller(db)

@router.put("", response_model=BaseSuccessResponseDTO, summary="Update company configuration with logo")
async def update_company(
    name: Optional[str] = Form(None),
    code: Optional[str] = Form(None),
    email: Optional[str] = Form(None),
    contact_address: Optional[str] = Form(None),
    phone: Optional[str] = Form(None),
    website: Optional[str] = Form(None),
    currency_name: Optional[str] = Form(None),
    currency_symbol: Optional[str] = Form(None),
    currency_code: Optional[str] = Form(None),
    logo: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    try:
        logo_path = None
        if logo:
            logo_path = await save_uploaded_file(logo, "company_logo")
            
        company_update = CompanyUpdateDTO(
            name=name,
            code=code,
            email=email,
            contact_address=contact_address,
            phone=phone,
            website=website,
            currency_name=currency_name,
            currency_symbol=currency_symbol,
            currency_code=currency_code,
            logo=logo_path
        )
        
        return await update_company_controller(db, company_update)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
