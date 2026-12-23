from sqlalchemy import Column, String, Integer, Float, UUID, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database.database_connection import Base
import uuid
class Product(Base):
    __tablename__ = "products"

    id = Column(UUID(as_uuid=True), primary_key=True,default=uuid.uuid4)
    name = Column(String(150), unique=True, nullable=False)
    description = Column(String(200))
    categories = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)

    product_base = relationship("Order", back_populates="product")

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(150), unique=True, nullable=False)

    user_base = relationship("Order", back_populates="user")

class Order(Base):
    __tablename__ = "orders"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    order_date = Column(Date, nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"),nullable=False)
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"),nullable=False)

    user = relationship("User", back_populates="user_base")
    product = relationship("Product", back_populates="product_base")

    @property
    def user_name(self) -> str:
        return self.user.name if self.user else ""

    @property
    def product_name(self) -> str:
        return self.product.name if self.product else ""