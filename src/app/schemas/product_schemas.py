from pydantic import BaseModel, Field, ConfigDict
from enum import Enum
from uuid import UUID

class CategoriesEnum(str, Enum):
    GAMING = "gaming"
    UTILITY = "utility"
    STUDY = "study"


class Createproduct(BaseModel):
    name:str
    description:str = Field(..., max_length=250)
    categories: CategoriesEnum = Field(default=CategoriesEnum.UTILITY)
    price:float
    quantity:int

class ProductUpdate(BaseModel):
    name: str | None=None
    description:str | None=None
    categories:CategoriesEnum | None=None
    price:float | None=None
    quantity:int | None=None


class ProductResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)
    id:UUID
    name:str
    description:str
    categories:str
    price:float
    quantity:int