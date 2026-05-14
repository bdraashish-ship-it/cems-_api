from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.core.database import get_db
from app.models.material_category import MaterialCategory
from app.schemas.request.material_category_req_dto import MaterialCategoryCreateDTO, MaterialCategoryUpdateDTO
from app.schemas.response.material_category_response_dto import MaterialCategoryResponseDTO
from app.schemas.response.response import BaseResponseDTO
from typing import List, Optional

router = APIRouter()

@router.get("", response_model=BaseResponseDTO, summary="Get all material categories")
async def get_all_material_categories(
    active_only: bool = False,
    db: AsyncSession = Depends(get_db)
):
    try:
        query = select(MaterialCategory)
        if active_only:
            query = query.where(MaterialCategory.is_active == True)
        
        query = query.order_by(MaterialCategory.id.desc())
        result = await db.execute(query)
        rows = result.scalars().all()
        data_list = [MaterialCategoryResponseDTO.model_validate(row) for row in rows]
        
        return BaseResponseDTO(
            success=True, 
            status=200, 
            message="Material categories fetched successfully",
            totalcount=len(data_list), 
            data=data_list
        )
    except Exception as e:
        return BaseResponseDTO(
            success=False, 
            status=500, 
            message=f"Error fetching material categories: {str(e)}",
            totalcount=0, 
            data=None
        )

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get material category by ID")
async def get_material_category_by_id(id: int, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(MaterialCategory).where(MaterialCategory.id == id))
        row = result.scalar_one_or_none()
        if not row:
            return BaseResponseDTO(success=False, status=404, message="Material category not found", totalcount=0, data=None)
        
        return BaseResponseDTO(
            success=True,
            status=200,
            message="Material category fetched successfully",
            totalcount=1,
            data=MaterialCategoryResponseDTO.model_validate(row)
        )
    except Exception as e:
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.post("", response_model=BaseResponseDTO, summary="Create new material category")
async def create_material_category(data: MaterialCategoryCreateDTO, db: AsyncSession = Depends(get_db)):
    try:
        # Check if exists
        exist_result = await db.execute(select(MaterialCategory).where(MaterialCategory.name == data.name))
        if exist_result.scalar_one_or_none():
            return BaseResponseDTO(success=False, status=400, message="Material category with this name already exists", totalcount=0, data=None)

        new_cat = MaterialCategory(**data.model_dump())
        db.add(new_cat)
        await db.commit()
        await db.refresh(new_cat)
        
        return BaseResponseDTO(
            success=True,
            status=201,
            message="Material category created successfully",
            totalcount=1,
            data=MaterialCategoryResponseDTO.model_validate(new_cat)
        )
    except Exception as e:
        await db.rollback()
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.put("/{id}", response_model=BaseResponseDTO, summary="Update material category")
async def update_material_category(id: int, data: MaterialCategoryUpdateDTO, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(MaterialCategory).where(MaterialCategory.id == id))
        cat = result.scalar_one_or_none()
        if not cat:
            return BaseResponseDTO(success=False, status=404, message="Material category not found", totalcount=0, data=None)
        
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(cat, key, value)
            
        await db.commit()
        await db.refresh(cat)
        
        return BaseResponseDTO(
            success=True,
            status=200,
            message="Material category updated successfully",
            totalcount=1,
            data=MaterialCategoryResponseDTO.model_validate(cat)
        )
    except Exception as e:
        await db.rollback()
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.patch("/{id}/status", response_model=BaseResponseDTO, summary="Toggle material category status")
async def toggle_material_category_status(id: int, is_active: bool, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(MaterialCategory).where(MaterialCategory.id == id))
        cat = result.scalar_one_or_none()
        if not cat:
            return BaseResponseDTO(success=False, status=404, message="Material category not found", totalcount=0, data=None)
        
        cat.is_active = is_active
        await db.commit()
        
        return BaseResponseDTO(
            success=True,
            status=200,
            message=f"Material category {'activated' if is_active else 'deactivated'} successfully",
            totalcount=1,
            data=None
        )
    except Exception as e:
        await db.rollback()
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.delete("/{id}", response_model=BaseResponseDTO, summary="Soft delete material category")
async def delete_material_category(id: int, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(MaterialCategory).where(MaterialCategory.id == id))
        cat = result.scalar_one_or_none()
        if not cat:
            return BaseResponseDTO(success=False, status=404, message="Material category not found", totalcount=0, data=None)
        
        cat.is_active = False
        await db.commit()
        
        return BaseResponseDTO(
            success=True,
            status=200,
            message="Material category archived successfully",
            totalcount=1,
            data=None
        )
    except Exception as e:
        await db.rollback()
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)
