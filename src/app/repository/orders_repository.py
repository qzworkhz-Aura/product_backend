from sqlalchemy.orm import Session, joinedload
from app.database.database_schemas import Order, User, Product
from app.schemas.orders_schemas import CreateOrder, OrderResponse
from fastapi import Depends
from app.database.database_connection import get_db
from uuid import UUID

class OrderRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def create_order(self, schema:CreateOrder) -> OrderResponse:
        product = self.db.query(Product).filter(Product.name == schema.product_name).first()
        user = self.db.query(User).filter(User.name == schema.user_name).first()

        product_id = product.id
        user_id = user.id
        new_order = Order(
            order_date=schema.order_date,
            user_id=user_id,
            product_id=product_id
        )
        self.db.add(new_order)
        self.db.commit()
        self.db.refresh(new_order)
        return OrderResponse(
            id=new_order.id,
            user_name=user.name,
            product_name=product.name,
            order_date=new_order.order_date
        )

    def list_order(self, skip:int=0, limit:int=10) -> list[OrderResponse]:
        order = self.db.query(Order).offset(skip).limit(limit).all()
        return order

    def order_by_id(self, order_id:UUID) -> OrderResponse:
        return self.db.query(Order).filter(Order.id == order_id).first()

    def delete_order(self, order_id:UUID) -> OrderResponse:
        response = (
            self.db.query(Order).options(joinedload(Order.user), joinedload(Order.product))
            .filter(Order.id == order_id).first()
        )
        if not response:
            return None

        order_data=OrderResponse.model_validate(response)
        
        self.db.delete(response)
        self.db.commit()
        return order_data