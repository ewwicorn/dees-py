from pydantic import BaseModel

from uuid import UUID

from app.core.enums import UserRole

class DeleteUserOut(BaseModel):
    message: str
    deleted_user_id: UUID

class AddUserRequest(BaseModel):
    login: str
    password: str
    first_name: str
    last_name: str
    role: UserRole = UserRole.student

class EditUserRequest(BaseModel):
    login: str
    password: str
    first_name: str
    last_name: str
    role: UserRole

class UserOut(BaseModel):
    id: UUID
    login: str
    first_name: str
    last_name: str
    role: UserRole
    
    class Config:
        from_attributes = True

