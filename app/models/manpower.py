from sqlalchemy import String, Boolean, Integer, DateTime, Text, ForeignKey, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.core.database import Base
from datetime import datetime, date
from typing import List, Optional

class Manpower(Base):
    __tablename__ = "manpower_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(String(200), nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=True)
    email: Mapped[str] = mapped_column(String(150), nullable=True)
    gender_id: Mapped[int] = mapped_column(Integer, ForeignKey("gender_tb.id"), nullable=True)
    designation_id: Mapped[int] = mapped_column(Integer, ForeignKey("designations.id"), nullable=True)
    address: Mapped[str] = mapped_column(String(400), nullable=True)
    profile_photo: Mapped[str] = mapped_column(String(500), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    gender_rel = relationship("Gender", lazy="joined")
    designation_rel = relationship("Designation", lazy="joined")
    documents = relationship("ManpowerDocument", back_populates="manpower_rel", lazy="selectin", cascade="all, delete-orphan")

class ManpowerDocument(Base):
    __tablename__ = "manpower_documents_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    manpower_id: Mapped[int] = mapped_column(Integer, ForeignKey("manpower_tb.id"), nullable=False)
    document_type_id: Mapped[int] = mapped_column(Integer, ForeignKey("document_types.id"), nullable=False)
    document_file: Mapped[str] = mapped_column(String(500), nullable=False)
    document_number: Mapped[str] = mapped_column(String(100), nullable=True)
    expiry_date: Mapped[date] = mapped_column(Date, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    manpower_rel = relationship("Manpower", back_populates="documents")
    document_type_rel = relationship("DocumentType", lazy="joined")
