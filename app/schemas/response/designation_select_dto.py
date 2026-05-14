from pydantic import BaseModel

class DesignationSelectDTO(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}
