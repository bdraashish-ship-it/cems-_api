from sqlalchemy import String, Boolean, Integer, DateTime, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.core.database import Base
from datetime import datetime
from typing import Optional, List

class Client(Base):
    __tablename__ = "client_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)

    # Core Info
    salutation_id: Mapped[int] = mapped_column(Integer, ForeignKey("salutation_tb.id"), nullable=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    contact_person: Mapped[str] = mapped_column(String(200), nullable=True)
    email: Mapped[str] = mapped_column(String(150), nullable=True, unique=True, index=True)
    phone: Mapped[str] = mapped_column(String(20), nullable=True)
    address: Mapped[str] = mapped_column(String(400), nullable=True)
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey("country_tb.id"), nullable=True)
    information: Mapped[str] = mapped_column(Text, nullable=True)

    # Personal Info
    gender_id: Mapped[int] = mapped_column(Integer, ForeignKey("gender_tb.id"), nullable=True)
    occupation: Mapped[str] = mapped_column(String(200), nullable=True)
    photo: Mapped[str] = mapped_column(String(500), nullable=True)

    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    projects = relationship("Project", back_populates="client_rel", lazy="select")
    salutation_rel = relationship("Salutation", lazy="joined")
    gender_rel = relationship("Gender", lazy="joined")
    country_rel = relationship("Country", lazy="joined")
    documents = relationship("ClientDocument", back_populates="client_rel", lazy="selectin", cascade="all, delete-orphan")

    @property
    def salutation(self) -> Optional[str]:
        return self.salutation_rel.name if self.salutation_rel else None

    @property
    def gender(self) -> Optional[str]:
        return self.gender_rel.name if self.gender_rel else None

    @property
    def country(self) -> Optional[str]:
        return self.country_rel.name if self.country_rel else None

class ClientDocument(Base):
    __tablename__ = "client_documents_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    client_id: Mapped[int] = mapped_column(Integer, ForeignKey("client_tb.id"), nullable=False)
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
    client_rel = relationship("Client", back_populates="documents")
    document_type_rel = relationship("DocumentType", lazy="joined")

    @property
    def document_type(self) -> Optional[str]:
        return self.document_type_rel.name if self.document_type_rel else None
