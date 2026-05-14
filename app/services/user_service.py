# app/services/user_service.py
# Consolidated user service combining auth, create, read, update, and status operations

from logging import debug
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy.orm import aliased
from sqlalchemy.exc import SQLAlchemyError
from passlib.context import CryptContext
from app.models.user import SoftwareUser, generate_unique_username
from app.schemas.request.create_user_req_dto import UserCreateDTO
from app.schemas.response.response import BaseErrorResponseDTO, BaseResponseDTO, BaseSuccessResponseDTO
from app.schemas.response.softwareUserResponseDto import softwareUserResponseDto
from app.schemas.user import UserUpdate
from app.services.logger_service import logger
from app.core.file_utils import save_uploaded_file
from app.core.config import settings
from fastapi import HTTPException, UploadFile
import jwt
import re
from datetime import datetime, timedelta

# ============================================================================
# CONFIG & PASSWORD CONTEXT
# ============================================================================

JWT_SECRET_KEY = settings.SECRET_KEY
JWT_REFRESH_SECRET_KEY = settings.SECRET_KEY
JWT_ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES
REFRESH_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 days

pwd_context = CryptContext(schemes=["pbkdf2_sha256", "bcrypt"], deprecated="auto")

# ============================================================================
# AUTH SERVICE - Password hashing & token management
# ============================================================================

class AuthService:
    """Centralized authentication service with access + refresh tokens."""

    # -------- Password Hashing --------
    def hash_password(self, password: str) -> str:
        """Hash a plain password using bcrypt."""
        if not password:
            raise ValueError("Password cannot be empty")
        return pwd_context.hash(password)

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """Verify a plain password against the hashed password."""
        if not plain_password or not hashed_password:
            return False
        try:
            print(f"DEBUG: Verifying password. Hash length: {len(hashed_password)}, Prefix: {hashed_password[:15]}")
            return pwd_context.verify(plain_password, hashed_password)
        except Exception as e:
            print(f"DEBUG: Passlib error: {str(e)}")
            return False

    # -------- Authenticate User --------
    async def authenticate_user(self, db: AsyncSession, email: str, password: str):
        """
        Authenticate user by email & password.
        Returns the user object if valid, else None.
        """
        result = await db.execute(select(SoftwareUser).where(SoftwareUser.email == email))
        user = result.scalar_one_or_none()
        if not user:
            print(f"DEBUG: User not found for email: {email}")
            return None
        print(f"DEBUG: Authenticating {email}. Hash in DB: {user.hashed_password}")
        if not self.verify_password(password, user.hashed_password):
            return None
        return user

    # -------- Token Creation --------
    def create_access_token(self, user: SoftwareUser) -> str:
        """
        Create a JWT access token encoding:
        user_id, role_id, email, username
        """
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        payload = {
            "user_id": user.id,
            "role_id": user.role_id,
            "email": user.email,
            "username": user.username,
            "exp": expire
        }
        return jwt.encode(payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)

    def create_refresh_token(self, user: SoftwareUser) -> str:
        """
        Create a JWT refresh token encoding:
        user_id, role_id, email, username
        """
        expire = datetime.utcnow() + timedelta(minutes=REFRESH_TOKEN_EXPIRE_MINUTES)
        payload = {
            "user_id": user.id,
            "role_id": user.role_id,
            "email": user.email,
            "username": user.username,
            "exp": expire
        }
        return jwt.encode(payload, JWT_REFRESH_SECRET_KEY, algorithm=JWT_ALGORITHM)

    # -------- Token Decoding --------
    def decode_token_payload(self, token: str, is_refresh: bool = False) -> dict:
        """
        Decode a JWT token and return the payload.
        Used as a lightweight helper to get user_id and role_id.
        """
        secret = JWT_REFRESH_SECRET_KEY if is_refresh else JWT_SECRET_KEY
        try:
            return jwt.decode(token, secret, algorithms=[JWT_ALGORITHM])
        except jwt.ExpiredSignatureError:
            raise HTTPException(status_code=401, detail="Token expired")
        except jwt.InvalidTokenError:
            raise HTTPException(status_code=401, detail="Invalid token")

    def decode_access_token(self, token: str) -> dict:
        """Decode an access token. Raises HTTPException if invalid/expired."""
        return self.decode_token_payload(token, is_refresh=False)

    def decode_refresh_token(self, token: str) -> dict:
        """Decode a refresh token. Raises HTTPException if invalid/expired."""
        return self.decode_token_payload(token, is_refresh=True)

    # -------- Refresh Token Logic --------
    async def refresh_access_token(self, db: AsyncSession, refresh_token: str) -> dict:
        """
        Generate a new access token using a valid refresh token.
        """
        payload = self.decode_refresh_token(refresh_token)
        user_id = payload.get("user_id")

        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid refresh token payload")

        result = await db.execute(select(SoftwareUser).where(SoftwareUser.id == user_id))
        user = result.scalar_one_or_none()

        if not user or not user.is_active:
            raise HTTPException(status_code=401, detail="User not found or inactive")

        new_access_token = self.create_access_token(user)
        return {
            "access_token": new_access_token,
            "token_type": "bearer"
        }


# ============================================================================
# USER SERVICE - Create, read, update, and manage users
# ============================================================================

class SoftwareUserService:
    """Service for managing software users."""

    def __init__(self, auth_service: AuthService):
        """Initialize with auth service dependency."""
        self.auth_service = auth_service

    async def create_user(
        self,
        db: AsyncSession,
        user: UserCreateDTO,
        document_file: UploadFile = None,
        profile_photo: UploadFile = None
    ) -> BaseResponseDTO | BaseErrorResponseDTO:
        """
        Create a new user with full business logic, including:
        - Password validation
        - File uploads
        - Duplicate email check
        """
        try:
            # 1️⃣ Validate password strength
            password = user.password

            if len(password) < 8:
                return BaseErrorResponseDTO(success=False, status=400, message="Password must be at least 8 characters")
            if not re.search(r"[A-Z]", password):
                return BaseErrorResponseDTO(success=False, status=400, message="Password must contain at least one uppercase letter")
            if not re.search(r"[a-z]", password):
                return BaseErrorResponseDTO(success=False, status=400, message="Password must contain at least one lowercase letter")
            if not re.search(r"\d", password):
                return BaseErrorResponseDTO(success=False, status=400, message="Password must contain at least one number")
            if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
                return BaseErrorResponseDTO(success=False, status=400, message="Password must contain at least one special character")

            # 2️⃣ Check for duplicate email
            result = await db.execute(select(SoftwareUser).where(SoftwareUser.email == user.email))
            if result.scalar_one_or_none():
                logger.warning(f"[UserService] Email already exists: {user.email}")
                return BaseErrorResponseDTO(success=False, status=400, message="Email already exists")

            # 3️⃣ Handle file uploads
            if document_file:
                user.document_file = await save_uploaded_file(document_file, folder="document")
            if profile_photo:
                user.profile_photo = await save_uploaded_file(profile_photo, folder="profile_photo")

            unique_username = await generate_unique_username(
                first_name=user.first_name,
                last_name=user.last_name,
                db=db
            )

            # 4️⃣ Create user object
            db_user = SoftwareUser(
                first_name=user.first_name,
                last_name=user.last_name,
                email=user.email,
                phone_number=user.phone_number,
                hashed_password=self.auth_service.hash_password(password),
                normalized_password=user.password,
                username=unique_username,
                role_id=user.role_id,
                gender_id=user.gender_id,
                profile_photo=user.profile_photo,
                document_file=user.document_file,
                document_type_id=user.document_type_id,
                document_number=user.document_number,
                has_software_access=int(user.has_software_access),
                is_active=int(user.is_active),
                created_by=user.created_by
            )

            # 5️⃣ Save to DB
            db.add(db_user)
            await db.commit()
            await db.refresh(db_user)

            logger.info(f"[UserService] User created successfully: {db_user.email}")

            return BaseSuccessResponseDTO(
                success=True,
                status=201,
                message="User created successfully"
            )

        except SQLAlchemyError as e:
            logger.error(f"[UserService] Database error while creating user: {e}")
            await db.rollback()
            return BaseErrorResponseDTO(
                success=False,
                status=500,
                message="Database error occurred while creating user"
            )

        except Exception as e:
            logger.error(f"[UserService] Unexpected error while creating user: {e}")
            await db.rollback()
            return BaseErrorResponseDTO(
                success=False,
                status=500,
                message="Unexpected error occurred while creating user"
            )

    async def get_user_by_id(self, db: AsyncSession, user_id: int):
        """Get a user by ID."""
        return await db.get(SoftwareUser, user_id)

    async def get_all_users(
        self,
        db: AsyncSession,
        page: int | None = None,
        page_size: int | None = None,
        is_active: bool | None = None
    ) -> BaseResponseDTO:
        """
        Get all users with optional pagination and active status filtering.
        """
        try:
            # ✅ Aliases for self join
            Creator = aliased(SoftwareUser)
            Updater = aliased(SoftwareUser)

            query = (
                select(SoftwareUser, Creator, Updater)
                .outerjoin(Creator, SoftwareUser.created_by == Creator.id)
                .outerjoin(Updater, SoftwareUser.last_updated_by == Updater.id)
            )

            # ✅ Apply is_active filter
            if is_active is not None:
                query = query.where(SoftwareUser.is_active == is_active)

            query = query.order_by(SoftwareUser.last_updated_at.desc())

            # ✅ Efficient count
            count_query = select(func.count()).select_from(SoftwareUser)
            if is_active is not None:
                count_query = count_query.where(SoftwareUser.is_active == is_active)

            total_result = await db.execute(count_query)
            total_count = total_result.scalar_one()

            # ✅ Pagination
            if page and page_size:
                offset = (page - 1) * page_size
                query = query.offset(offset).limit(page_size)

            result = await db.execute(query)
            rows = result.all()

            user_list: List[softwareUserResponseDto] = []

            for user, creator, updater in rows:

                created_by_name = (
                    f"{creator.first_name} {creator.last_name}"
                    if creator else None
                )

                updated_by_name = (
                    f"{updater.first_name} {updater.last_name}"
                    if updater else None
                )

                dto = softwareUserResponseDto.model_validate({
                    **user.__dict__,
                    "gender": user.gender_rel.name if user.gender_rel else None,
                    "role": user.role_rel.name if user.role_rel else None,
                    "status": user.is_active,
                    "created_by": created_by_name,
                    "last_updated_by": updated_by_name,
                })

                user_list.append(dto)

            return BaseResponseDTO(
                success=True,
                status=200,
                message="Users fetched successfully",
                totalcount=total_count,
                data=user_list
            )

        except SQLAlchemyError as e:
            logger.error(f"[SoftwareUserService] Database error: {e}")
            return BaseResponseDTO(
                success=False,
                status=500,
                message="Database error occurred while fetching users",
                totalcount=0,
                data=None
            )

        except Exception as e:
            logger.error(f"[SoftwareUserService] Unexpected error: {e}")
            return BaseResponseDTO(
                success=False,
                status=500,
                message="Unexpected error occurred while fetching users",
                totalcount=0,
                data=None
            )

    async def update_user(
        self,
        db: AsyncSession,
        user_id: int,
        update_data: UserUpdate,
        updated_by: int,
    ):
        """Update a user's information."""

        # Get user
        user = await db.get(SoftwareUser, user_id)

        if not user:
            logger.warning(f"[UserService] User not found: ID={user_id}")
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        # Convert update data
        update_dict = update_data.model_dump(exclude_unset=True)

        # Password handling
        if "password" in update_dict and update_dict["password"]:
            user.hashed_password = self.auth_service.hash_password(
                update_dict["password"]
            )
            user.normalized_password = update_dict["password"]
            del update_dict["password"]

        # Dynamic update
        for field, value in update_dict.items():
            if hasattr(user, field):
                setattr(user, field, value)

        user.last_updated_by = updated_by

        # Save
        try:
            db.add(user)
            await db.commit()
            await db.refresh(user)

            logger.info(
                f"[UserService] User updated successfully: ID={user_id}"
            )

        except Exception as e:
            logger.error(f"[UserService] Update error: {e}")
            await db.rollback()
            raise HTTPException(
                status_code=500,
                detail="Internal server error"
            )

        return user

    async def update_user_status(self, db: AsyncSession, user_id: int, is_active: bool, updated_by: int):
        """Activate or deactivate a user."""
        user = await db.get(SoftwareUser, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        user.is_active = is_active
        user.last_updated_by = updated_by

        db.add(user)
        await db.commit()
        await db.refresh(user)

        status_msg = "activated" if is_active else "deactivated"
        return BaseSuccessResponseDTO(
            success=True,
            status=200,
            message=f"User {status_msg} successfully"
        )

    async def delete_user(self, db: AsyncSession, user_id: int):
        """Delete a user by ID."""
        user = await db.get(SoftwareUser, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        try:
            # Delete user
            await db.delete(user)
            await db.commit()

            logger.info(f"[UserService] User deleted successfully: ID={user_id}")

            return BaseSuccessResponseDTO(
                success=True,
                status=200,
                message="User deleted successfully"
            )

        except Exception as e:
            logger.error(f"[UserService] Error deleting user: {e}")
            await db.rollback()
            raise HTTPException(status_code=500, detail="Internal server error")


# ============================================================================
# SINGLETON INSTANCES & BACKWARDS COMPATIBILITY
# ============================================================================

auth_service = AuthService()
software_user_service = SoftwareUserService(auth_service)


# ============================================================================
# CONVENIENCE FUNCTIONS FOR BACKWARDS COMPATIBILITY
# ============================================================================

async def create_user(
    db: AsyncSession,
    user: UserCreateDTO,
    document_file: UploadFile = None,
    profile_photo: UploadFile = None
) -> BaseResponseDTO | BaseErrorResponseDTO:
    """Wrapper function for backwards compatibility."""
    return await software_user_service.create_user(db, user, document_file, profile_photo)


async def get_user_by_id_service(db: AsyncSession, user_id: int):
    """Wrapper function for backwards compatibility."""
    return await software_user_service.get_user_by_id(db, user_id)


async def update_user(
    db: AsyncSession,
    user_id: int,
    update_data: UserUpdate,
    updated_by: int,
):
    """Wrapper function for backwards compatibility."""
    return await software_user_service.update_user(db, user_id, update_data, updated_by)


async def update_user_status(db: AsyncSession, user_id: int, is_active: bool, updated_by: int):
    """Wrapper function for backwards compatibility."""
    return await software_user_service.update_user_status(db, user_id, is_active, updated_by)


async def delete_user(db: AsyncSession, user_id: int):
    """Wrapper function for backwards compatibility."""
    return await software_user_service.delete_user(db, user_id)
