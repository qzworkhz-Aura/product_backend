from fastapi import HTTPException, status, Depends
from app.repository.orders_repository import OrderRepository
from app.schemas.orders_schemas import CreateOrder, OrderResponse
from uuid import UUID

class OrderServices:
    def __init__(self, repo:OrderRepository = Depends(OrderRepository)):
        self.repo = repo

    def CreateOrder(self, schema:CreateOrder) -> OrderResponse:
        if not schema.user_name or not schema.product_name:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="nama kamu dan nama produk tidak boleh kosong")
        response = self.repo.create_order(schema)
        if not response:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
        return response

    def ListOrder(self, skip:int=0, limit:int=10) -> list[OrderResponse]:
        response=self.repo.list_order(skip, limit)
        if not response:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        return response

    def OrderByID(self, order_id:UUID) -> OrderResponse:
        response=self.repo.order_by_id(order_id)
        if not response:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        return response

    def DeleteOrder(self, order_id:UUID) -> OrderResponse:
        response = self.repo.delete_order(order_id)
        if not response:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        return response