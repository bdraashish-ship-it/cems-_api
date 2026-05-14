from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.core.database import get_db
from app.models.material_unit import MaterialUnit
from app.schemas.request.material_unit_req_dto import MaterialUnitCreateDTO, MaterialUnitUpdateDTO
from app.schemas.response.material_unit_response_dto import MaterialUnitResponseDTO
from app.schemas.response.response import BaseResponseDTO
from typing import Optional

router = APIRouter()

@router.get("", response_model=BaseResponseDTO, summary="Get all material units")
async def get_all_material_units(
    active_only: bool = False,
    db: AsyncSession = Depends(get_db)
):
    try:
        query = select(MaterialUnit)
        if active_only:
            query = query.where(MaterialUnit.is_active == True)
        
        query = query.order_by(MaterialUnit.id.desc())
        result = await db.execute(query)
        rows = result.scalars().all()
        data_list = [MaterialUnitResponseDTO.model_validate(row) for row in rows]
        
        return BaseResponseDTO(
            success=True, 
            status=200, 
            message="Material units fetched successfully",
            totalcount=len(data_list), 
            data=data_list
        )
    except Exception as e:
        return BaseResponseDTO(
            success=False, 
            status=500, 
            message=f"Error fetching material units: {str(e)}",
            totalcount=0, 
            data=None
        )

@router.get("/{id}", response_model=BaseResponseDTO, summary="Get material unit by ID")
async def get_material_unit_by_id(id: int, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(MaterialUnit).where(MaterialUnit.id == id))
        row = result.scalar_one_or_none()
        if not row:
            return BaseResponseDTO(success=False, status=404, message="Material unit not found", totalcount=0, data=None)
        
        return BaseResponseDTO(
            success=True,
            status=200,
            message="Material unit fetched successfully",
            totalcount=1,
            data=MaterialUnitResponseDTO.model_validate(row)
        )
    except Exception as e:
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.post("", response_model=BaseResponseDTO, summary="Create new material unit")
async def create_material_unit(data: MaterialUnitCreateDTO, db: AsyncSession = Depends(get_db)):
    try:
        # Check if exists
        exist_result = await db.execute(select(MaterialUnit).where(MaterialUnit.name == data.name))
        if exist_result.scalar_one_or_none():
            return BaseResponseDTO(success=False, status=400, message="Material unit with this name already exists", totalcount=0, data=None)

        new_unit = MaterialUnit(**data.model_dump())
        db.add(new_unit)
        await db.commit()
        await db.refresh(new_unit)
        
        return BaseResponseDTO(
            success=True,
            status=201,
            message="Material unit created successfully",
            totalcount=1,
            data=MaterialUnitResponseDTO.model_validate(new_unit)
        )
    except Exception as e:
        await db.rollback()
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.put("/{id}", response_model=BaseResponseDTO, summary="Update material unit")
async def update_material_unit(id: int, data: MaterialUnitUpdateDTO, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(MaterialUnit).where(MaterialUnit.id == id))
        unit = result.scalar_one_or_none()
        if not unit:
            return BaseResponseDTO(success=False, status=404, message="Material unit not found", totalcount=0, data=None)
        
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(unit, key, value)
            
        await db.commit()
        await db.refresh(unit)
        
        return BaseResponseDTO(
            success=True,
            status=200,
            message="Material unit updated successfully",
            totalcount=1,
            data=MaterialUnitResponseDTO.model_validate(unit)
        )
    except Exception as e:
        await db.rollback()
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.patch("/{id}/status", response_model=BaseResponseDTO, summary="Toggle material unit status")
async def toggle_material_unit_status(id: int, is_active: bool, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(MaterialUnit).where(MaterialUnit.id == id))
        unit = result.scalar_one_or_none()
        if not unit:
            return BaseResponseDTO(success=False, status=404, message="Material unit not found", totalcount=0, data=None)
        
        unit.is_active = is_active
        await db.commit()
        
        return BaseResponseDTO(
            success=True,
            status=200,
            message=f"Material unit {'activated' if is_active else 'deactivated'} successfully",
            totalcount=1,
            data=None
        )
    except Exception as e:
        await db.rollback()
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)

@router.delete("/{id}", response_model=BaseResponseDTO, summary="Soft delete material unit")
async def delete_material_unit(id: int, db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(select(MaterialUnit).where(MaterialUnit.id == id))
        unit = result.scalar_one_or_none()
        if not unit:
            return BaseResponseDTO(success=False, status=404, message="Material unit not found", totalcount=0, data=None)
        
        unit.is_active = False
        await db.commit()
        
        return BaseResponseDTO(
            success=True,
            status=200,
            message="Material unit archived successfully",
            totalcount=1,
            data=None
        )
    except Exception as e:
        await db.rollback()
        return BaseResponseDTO(success=False, status=500, message=str(e), totalcount=0, data=None)
