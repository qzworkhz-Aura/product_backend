from fastapi import FastAPI, Request
from app.routers.product_routes import product_route as product
import time
from app.routers.users_route import user_route as user
from app.routers.orders_routes import order_route as order
from app.core.logger import logger
app = FastAPI()
app.include_router(product)
app.include_router(user)
app.include_router(order)
@app.middleware("http")
async def log(request: Request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)

    process_time = (time.perf_counter() - start_time) * 1000

    logger.info(
        f"{request.method} | {request.url} | Status:{response.status_code} | duration: {process_time:.2f} ms"
    )

    return response

@app.get("/")
def parenthesses():
    return {"message":"Product-Backend is Online"}