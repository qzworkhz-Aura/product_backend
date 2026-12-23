from pydantic import BaseModel, ConfigDict, Field
from datetime import date
from uuid import UUID

class CreateOrder(BaseModel):
    order_date:date
    product_name:str
    user_name:str

class OrderResponse(BaseModel):
    id:UUID
    order_date:date
    product_name:str
    user_name:str

    model_config=ConfigDict(from_attributes=True)