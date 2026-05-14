from datetime import datetime, timezone
import logging
from fastapi import (
    APIRouter,
    Depends,
    Query,
    status,
    HTTPException,
    UploadFile,
    File,
    Form,
)
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.file_utils import save_uploaded_file
from app.dependencies.auth import get_current_user
from app.schemas.request.create_user_req_dto import UserCreateDTO
from app.schemas.response.response import BaseResponseDTO, BaseSuccessResponseDTO
from app.schemas.user import UserResponse, UserUpdate
from app.controllers.user import (
    create_user_controller,
    list_users_controller,
    get_user_controller,
    update_user_controller,
    update_user_status_controller,
)

logger = logging.getLogger(__name__)

# 🔥 PREFIX = /software/users
# 🔥 TAG = Software Users (Swagger)
router = APIRouter()

# -------------------------------------------------------------------
# CREATE USER (Token required)
# -------------------------------------------------------------------
@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=BaseSuccessResponseDTO,
    summary="Create software user",
)
async def create_user(
    first_name: str = Form(...),
    last_name: str = Form(...),
    middle_name: str | None = Form(None),
    gender_id: int = Form(...),
    phone_number: str | None = Form(None),
    email: str = Form(...),
    has_software_access: bool = Form(False),
    password: str = Form(...),
    role_id: int | None = Form(None),
    is_active: bool = Form(True),
    document_type_id: int | None = Form(None),
    document_number: str | None = Form(None),

    document_file: UploadFile | None = File(None),
    profile_photo: UploadFile | None = File(None),

    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),  # 🔐 TOKEN REQUIRED
):
    try:
        logger.info(f"[Software Users] Creating user by ID={current_user.id}")

        # ---------------- SAVE FILES ----------------
        document_filename = None
        profile_filename = None

        if document_file:
            document_filename = await save_uploaded_file(
                document_file, "document"
            )

        if profile_photo:
            profile_filename = await save_uploaded_file(
                profile_photo, "profile_photo"
            )

        # ---------------- CREATE DTO ----------------
        now = datetime.now(timezone.utc)
        user_dto = UserCreateDTO(
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            gender_id=gender_id,
            phone_number=phone_number,
            email=email,
            has_software_access=has_software_access,
            password=password,
            role_id=role_id,
            is_active=is_active,
            document_type_id=document_type_id,
            document_number=document_number,
            document_file=document_filename,
            profile_photo=profile_filename,
          # ✅ AUDIT FIELDS
            created_by=current_user.id,
            created_at=now,
            last_updated_by=current_user.id,
            last_updated_at=now,
        )

        return await create_user_controller(user_dto, db)

    except Exception as e:
        logger.exception("[Software Users] User creation failed")
        raise HTTPException(status_code=400, detail=str(e))

@router.get(
    "",
    response_model=BaseResponseDTO,
    summary="List software users",
)
async def list_users(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
    page: int = Query(None, ge=1, description="Page number for pagination"),
    page_size: int = Query(None, ge=1, le=100, description="Number of items per page"),
    is_active: bool = Query(None, description="Filter by active status"),
):
    logger.info("[Software Users] Listing users")
    return await list_users_controller(db, page=page, page_size=page_size, is_active=is_active)

@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get software user by ID",
)
async def get_user(
    user_id: int,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    logger.info(f"[Software Users] Fetching user ID={user_id}")
    return await get_user_controller(user_id, db)

@router.put(
    "/{user_id}",
    response_model=BaseSuccessResponseDTO,
    summary="Update software user",
)
async def update_user(
    user_id: int,
    first_name: str | None = Form(None),
    last_name: str | None = Form(None),
    middle_name: str | None = Form(None),
    gender_id: int | None = Form(None),
    phone_number: str | None = Form(None),
    email: str | None = Form(None),
    username: str | None = Form(None),
    has_software_access: bool | None = Form(None),
    role_id: int | None = Form(None),
    password: str | None = Form(None),
    is_active: bool | None = Form(None),
    document_type_id: int | None = Form(None),
    document_number: str | None = Form(None),
    document_file: UploadFile | None = File(None),
    profile_photo: UploadFile | None = File(None),
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        document_filename = (
            await save_uploaded_file(document_file, "document")
            if document_file else None
        )
        profile_photo_filename = (
            await save_uploaded_file(profile_photo, "profile_photo")
            if profile_photo else None
        )

        update_data = UserUpdate(
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            gender_id=gender_id,
            phone_number=phone_number,
            email=email,
            username=username,
            has_software_access=has_software_access,
            role_id=role_id,
            password=password,
            is_active=is_active,
            document_type_id=document_type_id,
            document_number=document_number,
            document_file=document_filename,
            profile_photo=profile_photo_filename,
        )

        logger.info(f"[Software Users] Updating user ID={user_id}")
        return await update_user_controller(
            user_id=user_id,
            update_data=update_data,
            db=db,
            updated_by=current_user.id,
        )

    except Exception as e:
        logger.exception("[Software Users] User update failed")
        raise HTTPException(status_code=400, detail=str(e))

@router.patch(
    "/{user_id}/status",
    response_model=BaseSuccessResponseDTO,
    summary="Update software user status",
)
async def update_user_status(
    user_id: int,
    is_active: bool,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user),
):
    logger.info(
        f"[Software Users] Updating user ID={user_id} status={is_active}"
    )
    return await update_user_status_controller(
        user_id=user_id,
        is_active=is_active,
        db=db,
        updated_by=current_user.id,
    )
