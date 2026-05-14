# app/routes/auth.py
import logging
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.controllers.login.login import login_controller
from app.services.user_service import auth_service
from app.schemas.request.login_req_dto import LoginRequestDTO
from app.schemas.response.login_res_dto import LoginResponseDTO
from app.core.database import get_db

logger = logging.getLogger(__name__)

router = APIRouter(
)

@router.post("", response_model=LoginResponseDTO, summary="User login")
async def login(payload: LoginRequestDTO, db: AsyncSession = Depends(get_db)):
    """
    Login a user and return JWT tokens (Access + Refresh)
    """
    return await login_controller(payload, db)

@router.post("/refresh", summary="Refresh access token")
async def refresh_token(refresh_token: str, db: AsyncSession = Depends(get_db)):
    """
    Obtain a new access token using a valid refresh token.
    """
    return await auth_service.refresh_access_token(db, refresh_token)
