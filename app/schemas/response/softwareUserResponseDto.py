from pydantic import BaseModel, model_validator
from datetime import datetime
from typing import Optional, Any, List


class softwareUserResponseDto(BaseModel):
    id: int
    first_name: str
    last_name: str
    middle_name: Optional[str]
    gender: Optional[str]
    role: Optional[str]
    phone_number: Optional[str]
    email: str
    profile_photo: Optional[str]
    has_software_access: bool
    status: bool
    document_type_id: Optional[int] = None
    document_number: Optional[str] = None
    documents: List[Any] = []

    # 🔥 IMPORTANT — allow string or int safely (Names from joins or IDs)
    created_by: Optional[Any] = None
    created_at: datetime
    last_updated_by: Optional[Any] = None
    last_updated_at: datetime

    model_config = {
        "from_attributes": True
    }

    @model_validator(mode="before")
    def map_status(cls, values):
        if not isinstance(values, dict):
            values = values.__dict__.copy()
        values["status"] = values.pop("is_active", None)
        return values
