from sqlalchemy import String, Boolean, Integer, DateTime, ForeignKey, Numeric, Text, Table, Column
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from datetime import datetime
from app.core.database import Base

# Association table for Project and Sites (Many-to-Many)
project_sites = Table(
    "project_sites_tb",
    Base.metadata,
    Column("project_id", Integer, ForeignKey("project_tb.id", ondelete="CASCADE"), primary_key=True),
    Column("site_id", Integer, ForeignKey("sites.id", ondelete="CASCADE"), primary_key=True),
)



class Project(Base):
    __tablename__ = "project_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)

    # Core Info
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    code: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    location: Mapped[str] = mapped_column(String(300), nullable=True)
    description: Mapped[str] = mapped_column(Text, nullable=True)

    # Timeline
    start_date: Mapped[str] = mapped_column(String(20), nullable=True)
    end_date: Mapped[str] = mapped_column(String(20), nullable=True)
    status_date: Mapped[str] = mapped_column(String(20), nullable=True)

    # Financial
    budget: Mapped[float] = mapped_column(Numeric(15, 2), nullable=True)

    # Status
    status_id: Mapped[int] = mapped_column(Integer, ForeignKey("status_tb.id"), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Foreign Keys
    client_id: Mapped[int] = mapped_column(Integer, ForeignKey("client_tb.id"), nullable=True)
    category_id: Mapped[int] = mapped_column(Integer, ForeignKey("project_category_tb.id"), nullable=True)

    # Audit Fields
    created_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    # Relationships
    status_rel = relationship("Status", lazy="joined")
    client_rel = relationship("Client", back_populates="projects", lazy="joined")
    category_rel = relationship("ProjectCategory", back_populates="projects", lazy="joined")
    
    # Many-to-Many with Sites
    sites = relationship("Site", secondary=project_sites, back_populates="projects")
    
    # One-to-Many with ProjectMembers (Employees with Leader status)
    members = relationship("ProjectMember", back_populates="project_rel", cascade="all, delete-orphan")
