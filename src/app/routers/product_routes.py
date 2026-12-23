from fastapi import HTTPException, status, Depends, APIRouter
from app.schemas.product_schemas import Createproduct, ProductResponse, ProductUpdate
from app.services.product_services import ProductServices
from uuid import UUID
product_route = APIRouter(prefix="/product", tags=["product"])

@product_route.post("/create", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def createproduct(schemas: Createproduct, services: ProductServices = Depends(ProductServices)):
    return services.CreateProduct(schemas)

@product_route.get("/all", response_model=list[ProductResponse])
def getallproduct(skip:int=0, limit:int=10, services: ProductServices = Depends(ProductServices)):
    return services.GetAllProduct(skip, limit)

@product_route.get("/", response_model=list[ProductResponse])
def getproductbyqueryparams(
    name:str | None=None,
    categories:str | None=None,
    price:float | None=None,
    quantity:int | None=None,
    services: ProductServices = Depends(ProductServices)
):
    return services.GetProductByQueryParams(name, categories, price, quantity)

@product_route.patch("/{product_id}/update", response_model=ProductResponse)
def updateproduct(product_id:UUID, schemas:ProductUpdate, services: ProductServices = Depends(ProductServices)) -> ProductResponse:
    return services.UpdateProduct(product_id, schemas)

@product_route.delete("/{product_id}/delete", response_model=ProductResponse)
def deleteproduct(product_id:UUID, services: ProductServices = Depends(ProductServices)) -> ProductResponse:
    return services.DeleteProduct(product_id)