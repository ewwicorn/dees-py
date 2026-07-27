from pydantic import BaseModel

from uuid import UUID

class CollectiveOut(BaseModel):
    id: UUID
    name: str

class CollectiveCreateRequest(BaseModel):
    name: str

class CollectiveAddMemberRequest(BaseModel):
    user_id: UUID

class CollectiveMemberOut(BaseModel):
    collective_id: UUID
    user_id: UUID