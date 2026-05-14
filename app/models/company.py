from sqlalchemy import String, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from datetime import datetime
from app.core.database import Base

class Company(Base):
    __tablename__ = "company_tb"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=True)
    email: Mapped[str] = mapped_column(String(200), nullable=True)
    contact_address: Mapped[str] = mapped_column(String(400), nullable=True)
    phone: Mapped[str] = mapped_column(String(20), nullable=True)
    website: Mapped[str] = mapped_column(String(200), nullable=True)
    logo: Mapped[str] = mapped_column(String(500), nullable=True)
    currency_name: Mapped[str] = mapped_column(String(50), nullable=True, default="Dollar")
    currency_symbol: Mapped[str] = mapped_column(String(10), nullable=True, default="$")
    currency_code: Mapped[str] = mapped_column(String(10), nullable=True, default="USD")
    
    # Audit Fields
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    last_updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
