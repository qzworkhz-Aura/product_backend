from sqlalchemy.orm import Session
from app.database.database_connection import get_db
from fastapi import Depends
from app.schemas.users_schemas import CreateUser, UserResponse, UserUpdate
from app.database.database_schemas import User
from app.core.logger import logger

class UserRepo:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def create_user(self, schemas: CreateUser) -> UserResponse:
        new_user = User(**schemas.model_dump())
        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)
        logger.info(f"User baru bernama {new_user.name} sudah dibuat!")
        return UserResponse.model_validate(new_user)

    def get_all_user(self, skip:int=0, limit:int=10) -> list[UserResponse]:
        return self.db.query(User).offset(skip).limit(limit).all()

    def get_user_by_name(self, user_name:str) -> UserResponse:
        user_exist = self.db.query(User).filter(User.name == user_name).first()
        return user_exist

    def update_user(self, username:str,schemas_update: UserUpdate) -> UserResponse:
        user_exist = self.db.query(User).filter(User.name == username).first()
        user_update = schemas_update.model_dump(exclude_unset=True)
        for key, value in user_update.items():
            setattr(user_exist, key, value)
        self.db.commit()
        self.db.refresh(user_exist)
        logger.info(f"user {user_exist.id} sudah diupdate")
        return user_exist

    def delete_user(self, username:str) -> UserResponse:
        response = self.db.query(User).filter(User.name == username).first()

        self.db.delete(response)
        self.db.commit()
        return response
