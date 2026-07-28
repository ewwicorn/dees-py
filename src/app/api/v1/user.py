from fastapi import APIRouter, Depends, HTTPException, status

from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.core.enums import UserRole
from app.models.user import User
from app.schemas.user import AddUserRequest, UserOut, EditUserRequest, DeleteUserOut
from app.core.security import hash_password
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["user"])

@router.post("/add", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def add_user(
    data: list[AddUserRequest], 
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != UserRole.admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
    
    result = await db.execute(select(User).where(User.login == data.login))
    existing = result.scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Login already registered")
    
    user = User(
        login=data.login,
        password_hash=hash_password(data.password),
        first_name=data.first_name,
        last_name=data.last_name,
        role=data.role
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

@router.get("/", response_model=list[UserOut])
async def get_users(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if current_user.role != UserRole.admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
    
    result = await db.execute(select(User))
    return result.scalars().all()

@router.put("/{id}", response_model=UserOut)
async def edit_user(
    id: UUID,
    data: EditUserRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != UserRole.admin:
        result = await db.execute(select(User).where(User.id == id, User.id == current_user.id))
        user = result.scalar_one_or_none()
        if user:
            user.login = data.login
            user.password = data.password
            user.first_name = data.first_name
            user.last_name = data.last_name
            await db.commit()
            await db.refresh(user)
            return user
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User to edit not found")
        
    result = await db.execute(select(User).where(User.id == id))
    user = result.scalar_one_or_none()
    if user:
        user.login = data.login
        user.password = data.password
        user.first_name = data.first_name
        user.last_name = data.last_name
        user.role = data.role
        await db.commit()
        await db.refresh(user)
        return user
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User to edit not found")

@router.delete("/{id}", response_model=DeleteUserOut)
async def edit_user(
    id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role != UserRole.admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
        
    result = await db.execute(select(User).where(User.id == id))
    user = result.scalar_one_or_none()
    if user:
        await db.delete(user)
        await db.commit()
        return {"message": "User deleted succefully", "deleted_user_id": id}
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User to delete not found")

