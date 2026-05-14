from sqlalchemy import String, Boolean, Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.core.database import Base
import re
from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

class SoftwareUser(Base):
    __tablename__ = "software_user_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)

    # Personal Information
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    middle_name: Mapped[str] = mapped_column(String(100), nullable=True)
    gender_id: Mapped[int] = mapped_column(Integer, ForeignKey("gender_tb.id"), nullable=False)

    # Contact Information
    phone_number: Mapped[str] = mapped_column(String(20), nullable=True)
    email: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)

    # File Storage
    document_type_id: Mapped[int] = mapped_column(Integer, ForeignKey("document_types.id"), nullable=True)
    document_file: Mapped[str] = mapped_column(String(255), nullable=True)
    document_number: Mapped[str] = mapped_column(String(100), nullable=True)
    profile_photo: Mapped[str] = mapped_column(String(255), nullable=True)

    # Software Access
    username: Mapped[str] = mapped_column(String(100), unique=True, index=True, nullable=False)
    has_software_access: Mapped[bool] = mapped_column(Boolean, default=False)
    role_id: Mapped[int] = mapped_column(Integer, ForeignKey("role_tb.id"), nullable=True)

    # Authentication
    normalized_password: Mapped[str] = mapped_column(String(255), nullable=True)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)

    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    gender_rel = relationship("Gender", back_populates="users", lazy="joined")
    role_rel = relationship("Role", back_populates="users", lazy="joined")
    document_type_rel = relationship("DocumentType", lazy="joined")
    documents = relationship("SoftwareUserDocument", back_populates="user_rel", lazy="selectin", cascade="all, delete-orphan")

    @property
    def gender(self) -> Optional[str]:
        return self.gender_rel.name if self.gender_rel else None

class SoftwareUserDocument(Base):
    __tablename__ = "software_user_documents_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("software_user_tb.id"), nullable=False)
    document_type_id: Mapped[int] = mapped_column(Integer, ForeignKey("document_types.id"), nullable=False)
    document_file: Mapped[str] = mapped_column(String(500), nullable=False)
    document_number: Mapped[str] = mapped_column(String(100), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    user_rel = relationship("SoftwareUser", back_populates="documents")
    document_type_rel = relationship("DocumentType", lazy="joined")

async def generate_unique_username(first_name: str, last_name: str, db: AsyncSession) -> str:
    first_clean = re.sub(r'[^a-zA-Z0-9]', '', first_name.lower())
    last_clean = re.sub(r'[^a-zA-Z0-9]', '', last_name.lower())
    base_username = f"{first_clean}{last_clean}"

    # Check if base username exists
    result = await db.execute(select(SoftwareUser).where(SoftwareUser.username == base_username))
    if not result.scalar_one_or_none():
        return base_username

    # Add a counter if it exists
    counter = 1
    while True:
        username = f"{base_username}{counter}"
        result = await db.execute(select(SoftwareUser).where(SoftwareUser.username == username))
        if not result.scalar_one_or_none():
            return username
        counter += 1