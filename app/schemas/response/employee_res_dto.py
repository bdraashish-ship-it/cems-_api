from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime

class EmployeeResponseDTO(BaseModel):
    id: int
    
    # IDs
    salutation_id: Optional[int]
    gender_id: Optional[int]
    designation_id: Optional[int]
    document_type_id: Optional[int]
    
    # String Names (populated from relationships)
    salutation: Optional[str] = None
    gender: Optional[str] = None
    designation: Optional[str] = None
    document_type: Optional[str] = None
    
    # Other Info
    full_name: str
    email: str
    phone: Optional[str]
    join_date: Optional[str]
    employee_code: Optional[str]
    blood_group: Optional[str]
    emergency_contact_name: Optional[str]
    emergency_contact_phone: Optional[str]
    information: Optional[str]
    profile_photo: Optional[str]
    document_file: Optional[str]
    is_active: bool
    
    # Audit
    created_by: Optional[Any] = None
    created_at: Optional[datetime]
    last_updated_by: Optional[Any] = None
    last_updated_at: Optional[datetime]

    model_config = {"from_attributes": True}
