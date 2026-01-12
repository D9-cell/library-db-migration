from typing import Optional
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from db.base import Base

class SystemConfig(Base):
    __tablename__ = "system_configs"

    key: Mapped[str] = mapped_column(String(100), primary_key=True)
    value: Mapped[Optional[str]] = mapped_column(String(255))
