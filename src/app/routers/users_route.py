from fastapi import HTTPException, APIRouter, status, Depends
from app.schemas.users_schemas import CreateUser, UserResponse, UserUpdate
from app.services.users_services import UserServices

user_route = APIRouter(prefix="/user", tags=["user"])

@user_route.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def createuser(schemas: CreateUser, services: UserServices = Depends(UserServices)):
    return services.CreateUser(schemas)

@user_route.get("/all", response_model=list[UserResponse])
def getalluser(skip:int=0, limit:int = 10, services: UserServices = Depends(UserServices)):
    return services.GetAllUser(skip, limit)

@user_route.get("/name", response_model=UserResponse)
def getuserbyname(user_name:str, services: UserServices = Depends(UserServices)):
    return services.GetUserByName(user_name)

@user_route.put("/update", response_model=UserResponse)
def updateuser(username:str, schema:UserUpdate, services: UserServices = Depends(UserServices)):
    return services.UpdateUser(username, schema)

@user_route.delete("/delete", response_model=UserResponse)
def deleteuser(username:str, services: UserServices = Depends(UserServices)):
    return services.DeleteUser(username)