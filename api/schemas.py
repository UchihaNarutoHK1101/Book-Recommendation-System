from pydantic import BaseModel, Field
from grind.models.base import Model


class Query(BaseModel):
    liked_ids: list[str]
    read_ids: list[str]
    models: list[Model] = Field(min_length=1)
    k: int = Field(ge=1, le=50)
