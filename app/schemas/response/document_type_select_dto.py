from pydantic import BaseModel

class DocumentTypeSelectDTO(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}
