# app/schemas/response.py
from pydantic import BaseModel
from typing import Any, Optional

class BaseResponseDTO(BaseModel):
    success: bool
    status: int
    message: str
    totalcount:int
    data: Optional[Any] = None

    model_config = {"from_attributes": True}


class BaseErrorResponseDTO(BaseModel):
    success: bool
    status: int
    message: str
    model_config = {"from_attributes": True}


class BaseSuccessResponseDTO(BaseModel):
    success: bool
    status: int
    message: str
    model_config = {"from_attributes": True}
