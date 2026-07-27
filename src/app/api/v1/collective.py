from fastapi import APIRouter, Depends, HTTPException, status

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.core.enums import UserRole
from app.models.collective import Collective
from app.models.user import User
from app.schemas.collective import CollectiveOut, CollectiveCreateRequest
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/collective", tags=["collective"])

@router.post("/create", response_model=CollectiveOut, status_code=status.HTTP_201_CREATED)
async def create(data: CollectiveCreateRequest, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != UserRole.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden", 
        )
    result = await db.execute(select(Collective).where(Collective.name == data.name))
    existing = result.scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Collective already created")
    
    collective = Collective(name=data.name)
    db.add(collective)
    await db.commit()
    await db.refresh(collective)
    return collective
