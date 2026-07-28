from fastapi import APIRouter, Depends, HTTPException, status

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from uuid import UUID

from app.db.session import get_db
from app.core.enums import UserRole
from app.models.collective import Collective, CollectiveMember
from app.models.user import User
from app.schemas.collective import CollectiveOut, CollectiveCreateRequest, CollectiveMemberOut, CollectiveAddMemberRequest
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/collectives", tags=["collective"])

@router.post("/create", response_model=CollectiveOut, status_code=status.HTTP_201_CREATED)
async def create_collective(
    data: CollectiveCreateRequest, 
    db: AsyncSession = Depends(get_db), 
    current_user: User = Depends(get_current_user)
    ):
    if current_user.role != UserRole.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden", 
        )
    result = await db.execute(
        select(Collective)
        .where(Collective.name == data.name)
        )
    existing = result.scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Collective already created")
    
    result = Collective(name=data.name)
    db.add(result)
    await db.commit()
    await db.refresh(result)
    return result

@router.get("/", response_model=list[CollectiveOut], status_code=status.HTTP_200_OK)
async def get_collectives(
    db: AsyncSession = Depends(get_db), 
    current_user: User = Depends(get_current_user)
    ):
    if current_user.role == UserRole.admin:
        result = await db.execute(select(Collective))
        return result.scalars().all()
    result = await db.execute(
        select(Collective)
        .join(CollectiveMember, CollectiveMember.collective_id == Collective.id)
        .where(CollectiveMember.user_id == current_user.id))
    return result.scalars().all()

@router.get("/{id}", response_model=CollectiveOut, status_code=status.HTTP_200_OK)
async def get_collective(
    id: UUID,
    db: AsyncSession = Depends(get_db), 
    current_user: User = Depends(get_current_user)
    ):
    if current_user.role == UserRole.admin:
        result = await db.execute(select(Collective).where(Collective.id == id))
        existing = result.scalar_one_or_none()
        if not existing:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Collective doesn't exist")
        return existing
    result = await db.execute(
        select(Collective)
        .join(CollectiveMember, CollectiveMember.collective_id == id)
        .where(CollectiveMember.user_id == current_user.id))
    existing = result.scalar_one_or_none()
    if not existing:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Collective doesn't exist")
    return existing

@router.post("/{id}/members", response_model=CollectiveMemberOut, status_code=status.HTTP_200_OK)
async def add_member_to_collective(
    id: UUID,
    data: CollectiveAddMemberRequest,
    db: AsyncSession = Depends(get_db), 
    current_user: User = Depends(get_current_user)
    ):
    if current_user.role != UserRole.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden", 
        )
    result = await db.execute(
        select(Collective)
        .where(Collective.id == id)
        )
    existing = result.scalar_one_or_none()
    if not existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="The collective doesn't exist")
    result = await db.execute(
            select(User)
            .where(User.id == data.user_id)
            )
    existing = result.scalar_one_or_none()
    if not existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="The user doesn't exist")
    result = await db.execute(
        select(CollectiveMember)
        .where(CollectiveMember.collective_id == id, CollectiveMember.user_id == data.user_id)
        )
    existing = result.scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="The user is already added to the collective")

    result = CollectiveMember(collective_id=id, user_id=data.user_id)
    db.add(result)
    await db.commit()
    await db.refresh(result)
    return result
    
@router.get("/{id}/members", response_model=list[CollectiveMemberOut], status_code=status.HTTP_200_OK)
async def get_collective(
    id: UUID,
    db: AsyncSession = Depends(get_db), 
    current_user: User = Depends(get_current_user)
):
    if current_user.role == UserRole.admin:
        result = await db.execute(select(CollectiveMember).where(CollectiveMember.collective_id == id))
        return result.scalars().all()
    result = await db.execute(
        select(CollectiveMember)
        .where(
            CollectiveMember.collective_id == id, 
            CollectiveMember.user_id == current_user.id
        )
    )
    return result.scalars().all()