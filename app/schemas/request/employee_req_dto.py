from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class EmployeeCreateDTO(BaseModel):
    salutation_id: Optional[int] = None
    full_name: str = Field(..., min_length=1, max_length=200)
    gender_id: Optional[int] = None
    email: EmailStr
    phone: Optional[str] = Field(None, max_length=20)
    join_date: Optional[str] = None
    designation_id: Optional[int] = None
    document_type_id: Optional[int] = None
    employee_code: Optional[str] = None
    blood_group: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None
    information: Optional[str] = None
    profile_photo: Optional[str] = None
    document_file: Optional[str] = None
    is_active: bool = True
    created_by: Optional[int] = None

    model_config = {"from_attributes": True}


class EmployeeUpdateDTO(BaseModel):
    salutation_id: Optional[int] = None
    full_name: Optional[str] = Field(None, max_length=200)
    gender_id: Optional[int] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=20)
    join_date: Optional[str] = None
    designation_id: Optional[int] = None
    document_type_id: Optional[int] = None
    employee_code: Optional[str] = None
    blood_group: Optional[str] = None
    emergency_contact_name: Optional[str] = None
    emergency_contact_phone: Optional[str] = None
    information: Optional[str] = None
    profile_photo: Optional[str] = None
    document_file: Optional[str] = None
    is_active: Optional[bool] = None

    model_config = {"from_attributes": True}
