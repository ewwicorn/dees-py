from pydantic import BaseModel

from uuid import UUID

from app.core.enums import UserRole
    
class LoginRequest(BaseModel):
    login: str
    password: str
    
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    
