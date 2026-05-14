from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserUpdate(BaseModel):
    # Personal Information
    first_name: Optional[str] = Field(None, min_length=1, max_length=100)
    last_name: Optional[str] = Field(None, min_length=1, max_length=100)
    middle_name: Optional[str] = Field(None, max_length=100)
    gender_id: Optional[int] = Field(None)  # Foreign key to gender_tb

    # Contact Information
    phone_number: Optional[str] = Field(None, max_length=20)
    email: Optional[EmailStr] = None

    # File Storage
    document_type_id: Optional[int] = None
    document_number: Optional[str] = Field(None, max_length=100)
    document_file: Optional[str] = Field(None, max_length=255)
    profile_photo: Optional[str] = Field(None, max_length=255)

    # Software Access
    username: Optional[str] = Field(None, min_length=1, max_length=100)
    has_software_access: Optional[bool] = None
    role_id: Optional[int] = Field(None)  # Foreign key to role_tb

    # Authentication
    password: Optional[str] = Field(None, min_length=6, max_length=72)  # bcrypt limit is 72 bytes

    # Status
    is_active: Optional[bool] = None

    # Audit
    last_updated_by: Optional[int] = Field(None)

class UserResponse(BaseModel):
    id: int

    # Personal Information
    first_name: str
    last_name: str
    middle_name: Optional[str]
    gender_id: Optional[int]  # Foreign key to gender_tb
    gender: Optional[str]  # Gender name (from relationship)

    # Contact Information
    phone_number: Optional[str]
    email: EmailStr

    # File Storage
    document_type_id: Optional[int]
    document_number: Optional[str]
    document_file: Optional[str]
    profile_photo: Optional[str]

    # Software Access
    username: str
    has_software_access: bool
    role_id: Optional[int]  # Foreign key to role_tb

    # Status
    is_active: bool

    # Audit Fields
    created_by: Optional[int]
    created_at: datetime
    last_updated_by: Optional[int]
    last_updated_at: datetime

    model_config = {"from_attributes": True}

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserLoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
