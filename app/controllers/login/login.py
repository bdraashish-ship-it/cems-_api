# app/controllers/auth.py
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.services.user_service import auth_service
from app.schemas.request.login_req_dto import LoginRequestDTO
from app.schemas.response.login_res_dto import LoginResponseDTO

async def login_controller(payload: LoginRequestDTO, db: AsyncSession) -> LoginResponseDTO:
    """
    Authenticate user and return only access and refresh tokens.
    """
    user = await auth_service.authenticate_user(db, payload.email, payload.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

    access_token = auth_service.create_access_token(user)
    refresh_token = auth_service.create_refresh_token(user)

    return LoginResponseDTO(
        access_token=access_token,
        refresh_token=refresh_token,
    )
