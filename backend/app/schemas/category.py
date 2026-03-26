from typing import Optional

from pydantic import BaseModel, Field

from app.models.category import CategoryType


class CategoryBase(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    type: CategoryType
    color: Optional[str] = Field(default=None, max_length=20)


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=120)
    type: Optional[CategoryType] = None
    color: Optional[str] = Field(default=None, max_length=20)


class CategoryOut(CategoryBase):
    id: str

    class Config:
        from_attributes = True
