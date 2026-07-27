import uuid

from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID

from app.db.base import Base
    
class Collective(Base):
    __tablename__ = "collectives"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), unique=True, nullable=False, index=True)

class CollectiveMember(Base):
    __tablename__ = "collective_members"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    collective_id = Column(UUID(as_uuid=True), ForeignKey("collectives.id"))
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))

class CollectiveSubject(Base):
    __tablename__ = "collective_subjects"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    collective_id = Column(UUID(as_uuid=True), ForeignKey("collectives.id"))
    subject_id = Column(UUID(as_uuid=True), ForeignKey("subjects.id"))
