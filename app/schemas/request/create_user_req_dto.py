from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


class UserCreateDTO(BaseModel):
    # ---------------- Personal Information ----------------
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    middle_name: Optional[str] = Field(None, max_length=100)
    gender_id: int

    # ---------------- Contact Information ----------------
    phone_number: Optional[str] = Field(None, max_length=20)
    email: EmailStr

    # ---------------- File Storage ----------------
    document_type_id: Optional[int] = None
    document_number: Optional[str] = None
    document_file: Optional[str] = None
    profile_photo: Optional[str] = None

    # ---------------- Software Access ----------------
    username: Optional[str] = None
    has_software_access: bool = False
    role_id: Optional[int] = None

    # ---------------- Authentication ----------------
    password: str = Field(..., min_length=6)

    # ---------------- Status ----------------
    is_active: bool = True

    # ---------------- Audit ----------------
    created_by: Optional[int] = None
    created_at: Optional[datetime] = None
    last_updated_by: Optional[int] = None
    last_updated_at: Optional[datetime] = None

    model_config = {"from_attributes": True}
