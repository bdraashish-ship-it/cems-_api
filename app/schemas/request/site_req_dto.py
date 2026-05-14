from pydantic import BaseModel, Field
from typing import Optional, List

class SiteImageDTO(BaseModel):
    image_path: str
    caption: Optional[str] = None
    is_primary: Optional[bool] = False

class SiteCreateDTO(BaseModel):
    name: str = Field(..., max_length=200)
    site_code: Optional[str] = Field(None, max_length=50)
    description: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    site_type_id: Optional[int] = None
    client_id: Optional[int] = None
    status_id: Optional[int] = None
    project_ids: Optional[List[int]] = [] # IDs of projects to associate with
    employee_ids: Optional[List[int]] = [] # IDs of employees to assign
    images: Optional[List[SiteImageDTO]] = []
    is_active: Optional[bool] = True

class SiteUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    site_code: Optional[str] = Field(None, max_length=50)
    description: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    status_date: Optional[str] = None # Added for updates
    site_type_id: Optional[int] = None
    client_id: Optional[int] = None
    status_id: Optional[int] = None
    project_ids: Optional[List[int]] = None
    employee_ids: Optional[List[int]] = None
    images: Optional[List[SiteImageDTO]] = None
    is_active: Optional[bool] = None
