from pydantic import BaseModel
from typing import Optional, Any, List
from datetime import datetime

class ClientResponseDTO(BaseModel):
    id: int
    
    # IDs
    salutation_id: Optional[int]
    gender_id: Optional[int]
    country_id: Optional[int]
    
    # String Names (from properties)
    salutation: Optional[str] = None
    gender: Optional[str] = None
    country: Optional[str] = None
    
    # Core Info
    name: str
    contact_person: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    address: Optional[str]
    information: Optional[str]
    
    # Personal Info
    occupation: Optional[str]
    photo: Optional[str]
    
    # Multiple Documents
    documents: List[Any] = []
    
    # Status & Audit
    is_active: bool
    created_by: Optional[Any] = None
    created_at: Optional[datetime]
    last_updated_by: Optional[Any] = None
    last_updated_at: Optional[datetime]

    model_config = {"from_attributes": True}
