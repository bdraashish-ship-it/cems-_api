from sqlalchemy import String, Boolean, Integer, DateTime, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.core.database import Base
from datetime import datetime
from typing import Optional

class Employee(Base):
    __tablename__ = "employee_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)

    # Personal Info
    salutation_id: Mapped[int] = mapped_column(Integer, ForeignKey("salutation_tb.id"), nullable=True)
    full_name: Mapped[str] = mapped_column(String(200), nullable=False)
    gender_id: Mapped[int] = mapped_column(Integer, ForeignKey("gender_tb.id"), nullable=True)
    email: Mapped[str] = mapped_column(String(150), unique=True, index=True, nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=True)
    employee_code: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=True)
    blood_group: Mapped[str] = mapped_column(String(10), nullable=True)

    # Employment
    join_date: Mapped[str] = mapped_column(String(20), nullable=True)
    designation_id: Mapped[int] = mapped_column(Integer, ForeignKey("designations.id"), nullable=True)
    document_type_id: Mapped[int] = mapped_column(Integer, ForeignKey("document_types.id"), nullable=True)
    emergency_contact_name: Mapped[str] = mapped_column(String(200), nullable=True)
    emergency_contact_phone: Mapped[str] = mapped_column(String(20), nullable=True)
    information: Mapped[str] = mapped_column(Text, nullable=True)

    # Files
    profile_photo: Mapped[str] = mapped_column(String(255), nullable=True)
    document_file: Mapped[str] = mapped_column(String(255), nullable=True)

    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    project_members = relationship("ProjectMember", back_populates="employee_rel", lazy="select")
    salutation_rel = relationship("Salutation", lazy="joined")
    gender_rel = relationship("Gender", lazy="joined")
    designation_rel = relationship("Designation", lazy="joined")
    document_type_rel = relationship("DocumentType", lazy="joined")

    @property
    def salutation(self) -> Optional[str]:
        return self.salutation_rel.name if self.salutation_rel else None

    @property
    def gender(self) -> Optional[str]:
        return self.gender_rel.name if self.gender_rel else None

    @property
    def designation(self) -> Optional[str]:
        return self.designation_rel.name if self.designation_rel else None

    @property
    def document_type(self) -> Optional[str]:
        return self.document_type_rel.name if self.document_type_rel else None
