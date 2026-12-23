from pydantic import BaseModel, ConfigDict, field_validator
from datetime import date
from uuid import UUID
import re
class CreateUser(BaseModel):
    name:str

    @field_validator("name")
    @classmethod
    def name_must_cannot_be_empty(cls, value:str):
        if not re.fullmatch(r"[A-Za-z0-9 ]+", value.strip()):
            raise ValueError("nama harus diisi tanpa menggunakan simbol")
        return value

class UserResponse(BaseModel):
    id:UUID
    name:str

    model_config=ConfigDict(from_attributes=True)

class UserUpdate(BaseModel):
    name:str | None=None