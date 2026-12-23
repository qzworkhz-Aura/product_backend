from fastapi import APIRouter, Depends, HTTPException, status
from app.services.orders_services import OrderServices
from app.schemas.orders_schemas import CreateOrder, OrderResponse
from uuid import UUID
order_route = APIRouter(prefix="/orders", tags=["orders"])

@order_route.post("/create", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def createorder(schema:CreateOrder, Services:OrderServices = Depends(OrderServices)):
    return Services.CreateOrder(schema)

@order_route.get("/all", response_model=list[OrderResponse])
def listorder(skip:int=0, limit:int=10, services: OrderServices = Depends(OrderServices)):
    return services.ListOrder(skip, limit)

@order_route.get("/{order_id}", response_model=OrderResponse)
def orderbyid(order_id:UUID, services:OrderServices = Depends(OrderServices)):
    return services.OrderByID(order_id)

@order_route.delete("/{order_id}", response_model=OrderResponse)
def deleteorder(order_id:UUID, services: OrderServices = Depends(OrderServices)):
    return services.DeleteOrder(order_id)