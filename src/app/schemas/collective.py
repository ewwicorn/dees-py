from pydantic import BaseModel

from uuid import UUID

class CollectiveOut(BaseModel):
    id: UUID
    name: str

class CollectiveCreateRequest(BaseModel):
    name: str