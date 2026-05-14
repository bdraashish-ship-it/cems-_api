from sqlalchemy import String, Boolean, Integer, DateTime, Text, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.core.database import Base

class Material(Base):
    __tablename__ = "material_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)

    # Core Info
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    category_id: Mapped[int] = mapped_column(Integer, ForeignKey("material_categories.id"), nullable=True)
    unit: Mapped[str] = mapped_column(String(50), nullable=True)           # kg, tons, bags, m3
    unit_id: Mapped[int] = mapped_column(Integer, ForeignKey("material_units.id"), nullable=True)
    quantity: Mapped[float] = mapped_column(Numeric(15, 3), nullable=True, default=0)
    unit_price: Mapped[float] = mapped_column(Numeric(15, 2), nullable=True, default=0)
    supplier: Mapped[str] = mapped_column(String(200), nullable=True)
    supplier_location: Mapped[str] = mapped_column(String(300), nullable=True)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    
    # Status
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    unit_rel = relationship("MaterialUnit")
    category_rel = relationship("MaterialCategory")
    details = relationship("MaterialDetail", back_populates="material", cascade="all, delete-orphan")
