from sqlalchemy import String, Boolean, Integer, DateTime, Text, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.core.database import Base


class Equipment(Base):
    __tablename__ = "equipment_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)

    # Core Info
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    type: Mapped[str] = mapped_column(String(100), nullable=True)         # Excavator, Crane, Mixer
    model: Mapped[str] = mapped_column(String(100), nullable=True)
    serial_number: Mapped[str] = mapped_column(String(100), nullable=True)
    daily_rate: Mapped[float] = mapped_column(Numeric(15, 2), nullable=True, default=0)
    description: Mapped[str] = mapped_column(Text, nullable=True)

    # Status: available | in_use | maintenance | retired
    status: Mapped[str] = mapped_column(String(20), default="available", nullable=False)

    # FK
    project_id: Mapped[int] = mapped_column(Integer, ForeignKey("project_tb.id"), nullable=True)

    # Active flag
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    project_rel = relationship("Project", back_populates="equipment", lazy="joined")
