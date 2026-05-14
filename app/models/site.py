from sqlalchemy import String, Integer, DateTime, Text, ForeignKey, Table, Column, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from datetime import datetime
from app.core.database import Base
from typing import List, Optional

# Association table for Site and Employees (Many-to-Many)
site_employees = Table(
    "site_employees_tb",
    Base.metadata,
    Column("site_id", Integer, ForeignKey("sites.id", ondelete="CASCADE"), primary_key=True),
    Column("employee_id", Integer, ForeignKey("employee_tb.id", ondelete="CASCADE"), primary_key=True),
)

class Site(Base):
    __tablename__ = "sites"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200), index=True, nullable=False)
    site_code: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=True)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    
    # Timeline
    start_date: Mapped[str] = mapped_column(String(20), nullable=True)
    end_date: Mapped[str] = mapped_column(String(20), nullable=True)
    status_date: Mapped[str] = mapped_column(String(20), nullable=True)
    
    site_type_id: Mapped[int] = mapped_column(Integer, ForeignKey("site_types.id"), nullable=True)
    client_id: Mapped[int] = mapped_column(Integer, ForeignKey("client_tb.id"), nullable=True)
    
    status_id: Mapped[int] = mapped_column(Integer, ForeignKey("status_tb.id"), nullable=True)
    
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    
    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    site_type = relationship("SiteType")
    client = relationship("Client")
    status_rel = relationship("Status")
    
    # Many-to-Many with Projects (defined in project.py via project_sites table)
    from app.models.project import project_sites
    projects = relationship("Project", secondary=project_sites, back_populates="sites")
    
    # Many-to-Many with Employees
    employees = relationship("Employee", secondary=site_employees, backref="assigned_sites")
    
    # One-to-Many with Site Images
    images = relationship("SiteImage", back_populates="site", cascade="all, delete-orphan")

    @property
    def status_name(self) -> Optional[str]:
        return self.status_rel.name if self.status_rel else None

class SiteImage(Base):
    __tablename__ = "site_images_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    site_id: Mapped[int] = mapped_column(Integer, ForeignKey("sites.id", ondelete="CASCADE"), nullable=False)
    image_path: Mapped[str] = mapped_column(String(500), nullable=False)
    caption: Mapped[str] = mapped_column(String(200), nullable=True)
    is_primary: Mapped[bool] = mapped_column(Boolean, default=False)
    
    # Audit Fields
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    site = relationship("Site", back_populates="images")
