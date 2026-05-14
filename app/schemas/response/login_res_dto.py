# app/schemas/response/login_res_dto.py
from pydantic import BaseModel

class LoginResponseDTO(BaseModel):
    access_token: str
    refresh_token: str
