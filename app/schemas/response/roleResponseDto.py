from pydantic import BaseModel, model_validator

class RoleResponseDTO(BaseModel):
    id: int
    name: str
    description: str | None
    status: bool 

    model_config = {
        "from_attributes": True
    }

    @model_validator(mode="before")
    def map_status(cls, values):
        if not isinstance(values, dict):
            values = values.__dict__.copy()
            values["status"] = values.pop("is_active", None)
        return values
