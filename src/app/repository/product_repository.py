from app.schemas.product_schemas import Createproduct, ProductResponse, ProductUpdate
from app.database.database_schemas import Product
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, status
from app.database.database_connection import get_db
from app.core.logger import logger
from uuid import UUID

class ProductRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def create_product(self, schemas: Createproduct) -> ProductResponse:
        new_product = Product(**schemas.model_dump())
        self.db.add(new_product)
        self.db.commit()
        self.db.refresh(new_product)
        logger.info(f"Task bernama {new_product.name} dengan id:{new_product.id} Selesai dibuat!")
        return ProductResponse.model_validate(new_product)

    def get_all_product(self, skip:int=0, limit:int=10) -> list[ProductResponse]:
        return self.db.query(Product).offset(skip).limit(limit).all()

    def update_product(self, product_id:UUID, schemas:ProductUpdate) -> ProductResponse:
        product_exist = self.db.query(Product).filter(Product.id == product_id).first()
        if not product_exist:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        product_update = schemas.model_dump(exclude_unset=True, exclude_none=True)
        for key, value in product_update.items():
            setattr(product_exist, key, value)

        self.db.commit()
        self.db.refresh(product_exist)
        return ProductResponse.model_validate(product_exist)

    def delete_product(self, product_id:UUID) -> ProductResponse:
        response = self.db.query(Product).filter(Product.id == product_id).first()
        if not response:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

        self.db.delete(response)
        self.db.commit()
        return ProductResponse.model_validate(response)

    #Query params:(name, categories, price, quantity)
    def get_product_by_query_param(
            self,
            name:str | None = None,
            categories:str | None = None,
            price:float | None = None,
            quantity:int | None = None
    ) -> list[ProductResponse]:
        query = self.db.query(Product)

        if name is not None:
            query = query.filter(Product.name.ilike(f"%{name}%"))
        if categories is not None:
            query = query.filter(Product.categories == categories)
        if price is not None:
            query = query.filter(Product.price == price)
        if quantity is not None:
            query = query.filter(Product.quantity == quantity)

        return query.all()