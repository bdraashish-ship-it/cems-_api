from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Type, Any, Optional
from app.core.database import get_db
from app.dependencies.auth import get_current_user
from app.services.base_service import BaseCRUDService
from pydantic import BaseModel
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO

def create_crud_router(
    service: BaseCRUDService,
    create_schema: Type[BaseModel],
    update_schema: Type[BaseModel],
    response_schema: Type[BaseModel],
    prefix: str,
    tags: list[str]
) -> APIRouter:
    router = APIRouter(prefix=prefix, tags=tags)

    @router.get("", response_model=BaseResponseDTO, summary=f"Get all {tags[0]}")
    async def get_all(
        db: AsyncSession = Depends(get_db),
        current_user = Depends(get_current_user),
        page: int = Query(None, ge=1),
        page_size: int = Query(None, ge=1, le=100)
    ):
        return await service.get_all(db, page, page_size)

    @router.get("/{id}", summary=f"Get {tags[0]} by ID")
    async def get_by_id(
        id: int,
        db: AsyncSession = Depends(get_db),
        current_user = Depends(get_current_user)
    ):
        return await service.get_by_id(db, id)

    @router.post("", summary=f"Create {tags[0]}")
    async def create(
        data: create_schema,
        db: AsyncSession = Depends(get_db),
        current_user = Depends(get_current_user)
    ):
        return await service.create(db, data, created_by=current_user.id)

    @router.put("/{id}", summary=f"Update {tags[0]}")
    async def update(
        id: int,
        data: update_schema,
        db: AsyncSession = Depends(get_db),
        current_user = Depends(get_current_user)
    ):
        return await service.update(db, id, data, updated_by=current_user.id)

    @router.delete("/{id}", summary=f"Delete {tags[0]}")
    async def delete(
        id: int,
        db: AsyncSession = Depends(get_db),
        current_user = Depends(get_current_user)
    ):
        return await service.delete(db, id)

    return router
