from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class ClientCreateDTO(BaseModel):
    salutation_id: Optional[int] = None
    name: str = Field(..., min_length=1, max_length=200)
    contact_person: Optional[str] = Field(None, max_length=200)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = Field(None, max_length=400)
    country_id: Optional[int] = None
    information: Optional[str] = None
    
    # Personal Info
    gender_id: Optional[int] = None
    occupation: Optional[str] = Field(None, max_length=200)
    photo: Optional[str] = Field(None, max_length=500)
    
    # Document Info
    document_type_id: Optional[int] = None
    document_number: Optional[str] = Field(None, max_length=100)
    document_file: Optional[str] = Field(None, max_length=500)
    
    is_active: bool = True
    created_by: Optional[int] = None

    model_config = {"from_attributes": True}


class ClientUpdateDTO(BaseModel):
    salutation_id: Optional[int] = None
    name: Optional[str] = Field(None, max_length=200)
    contact_person: Optional[str] = Field(None, max_length=200)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = Field(None, max_length=400)
    country_id: Optional[int] = None
    information: Optional[str] = None
    
    gender_id: Optional[int] = None
    occupation: Optional[str] = Field(None, max_length=200)
    photo: Optional[str] = Field(None, max_length=500)
    
    # Document Info
    document_type_id: Optional[int] = None
    document_number: Optional[str] = Field(None, max_length=100)
    document_file: Optional[str] = Field(None, max_length=500)
    
    is_active: Optional[bool] = None

    model_config = {"from_attributes": True}
