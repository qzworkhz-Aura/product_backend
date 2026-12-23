from fastapi import HTTPException, status, Depends
from app.repository.users_repository import UserRepo
from app.schemas.users_schemas import CreateUser, UserResponse, UserUpdate


class UserServices:
    def __init__(self, repo: UserRepo = Depends(UserRepo)):
        self.repo = repo

    def CreateUser(self, schemas: CreateUser) -> UserResponse:
        if not schemas.name or not schemas.name.strip():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Masukkan nama dengan benar dan tanpa angka bilangan")
        return self.repo.create_user(schemas)

    def GetAllUser(self, skip:int=0, limit:int=10) -> list[UserResponse]:
        user_exist = self.repo.get_all_user(skip, limit)
        if not user_exist:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        return user_exist

    def GetUserByName(self, user_name:str) -> UserResponse:
        if not user_name:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
        response = self.repo.get_user_by_name(user_name)
        if not response:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        return response

    def UpdateUser(self, username:str, schema_update:UserUpdate) -> UserResponse:
        if not username:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="username input kosong!")
        response = self.repo.update_user(username, schema_update)
        if not response:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User tidak ditemukan")
        return response

    def DeleteUser(self, username:str) -> UserResponse:
        response = self.repo.delete_user(username)
        if not response:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        return response