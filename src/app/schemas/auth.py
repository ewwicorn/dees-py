from pydantic import BaseModel

from uuid import UUID

from app.core.enums import UserRole

class RegisterRequest(BaseModel):
    login: str
    password: str
    first_name: str
    last_name: str
    role: UserRole = UserRole.student
    
class LoginRequest(BaseModel):
    login: str
    password: str
    
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    
class UserOut(BaseModel):
    id: UUID
    login: str
    first_name: str
    last_name: str
    role: UserRole
    
    class Config:
        from_attributes = True