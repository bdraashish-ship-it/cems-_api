from sqlalchemy import String, Boolean, Integer, DateTime, Text, ForeignKey, Numeric, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.core.database import Base
from datetime import datetime, date
from typing import Optional

class MaterialDetail(Base):
    __tablename__ = "material_details_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    
    material_id: Mapped[int] = mapped_column(Integer, ForeignKey("material_tb.id"), nullable=False)
    project_id: Mapped[int] = mapped_column(Integer, ForeignKey("project_tb.id"), nullable=False)
    site_id: Mapped[int] = mapped_column(Integer, ForeignKey("sites.id"), nullable=True)
    
    order_quantity: Mapped[float] = mapped_column(Numeric(15, 3), nullable=False, default=0)
    received_quantity: Mapped[float] = mapped_column(Numeric(15, 3), nullable=True, default=0)
    is_received: Mapped[bool] = mapped_column(Boolean, default=False)
    
    delivery_start_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    delivery_end_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    material = relationship("Material", back_populates="details")
    project = relationship("Project")
    site = relationship("Site")
