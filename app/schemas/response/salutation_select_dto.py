from pydantic import BaseModel

class SalutationSelectDTO(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}
