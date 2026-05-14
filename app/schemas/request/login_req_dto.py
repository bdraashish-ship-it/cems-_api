# app/schemas/request/login_req_dto.py
from pydantic import BaseModel, EmailStr, Field

class LoginRequestDTO(BaseModel):
    email: EmailStr = Field(..., description="User email for login")
    password: str = Field(..., min_length=6, description="User password")
