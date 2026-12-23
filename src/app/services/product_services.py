from fastapi import HTTPException, status, Depends
from app.schemas.product_schemas import Createproduct, ProductResponse, ProductUpdate
from app.repository.product_repository import ProductRepository
from uuid import UUID

class ProductServices:
    def __init__(self, repo: ProductRepository = Depends(ProductRepository)):
        self.repo = repo

    def CreateProduct(self, schemas: Createproduct) -> ProductResponse:
        if not schemas.name.strip() or not schemas.quantity and not schemas.price:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Masukkan Nama, Jumlah, dan Harga Produk")
        return self.repo.create_product(schemas)

    def GetAllProduct(self, skip:int=0, limit:int=10) -> list[ProductResponse]:
        product_exist = self.repo.get_all_product(skip, limit)
        if not product_exist:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        return product_exist

    def UpdateProduct(self, prodcut_id:UUID, schemas:ProductUpdate) -> ProductResponse:
        if not schemas.quantity or not schemas.price:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Masukkan nama, jumlah, dan harga produk")
        return self.repo.update_product(prodcut_id, schemas)

    def DeleteProduct(self, product_id:UUID):
        response = self.repo.delete_product(product_id)
        if not response:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
        return response


    def GetProductByQueryParams(
            self,
            name:str | None=None,
            categories:str | None = None,
            price:float | None=None,
            quantity:int | None=None
    ) -> list[ProductResponse]:
        product = self.repo.get_product_by_query_param(name, categories, price, quantity)
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        return product