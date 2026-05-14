from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class CompanyCreateDTO(BaseModel):
    name: str = Field(..., max_length=200)
    code: Optional[str] = Field(None, max_length=50)
    email: Optional[EmailStr] = None
    contact_address: Optional[str] = Field(None, max_length=400)
    phone: Optional[str] = Field(None, max_length=20)
    website: Optional[str] = Field(None, max_length=200)
    logo: Optional[str] = Field(None, max_length=500)
    currency_name: Optional[str] = Field(None, max_length=50)
    currency_symbol: Optional[str] = Field(None, max_length=10)
    currency_code: Optional[str] = Field(None, max_length=10)

class CompanyUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    code: Optional[str] = Field(None, max_length=50)
    email: Optional[EmailStr] = None
    contact_address: Optional[str] = Field(None, max_length=400)
    phone: Optional[str] = Field(None, max_length=20)
    website: Optional[str] = Field(None, max_length=200)
    logo: Optional[str] = Field(None, max_length=500)
    currency_name: Optional[str] = Field(None, max_length=50)
    currency_symbol: Optional[str] = Field(None, max_length=10)
    currency_code: Optional[str] = Field(None, max_length=10)
