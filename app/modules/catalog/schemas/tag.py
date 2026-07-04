from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class TagBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)


class TagCreate(TagBase):
    pass


class TagUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=100)


class TagRead(TagBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
