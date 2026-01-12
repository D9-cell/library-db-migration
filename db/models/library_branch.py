from typing import List, Optional
from sqlalchemy import BigInteger, String, Text, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class LibraryBranch(Base):
    __tablename__ = "library_branches"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    name: Mapped[Optional[str]] = mapped_column(String(100))
    address: Mapped[Optional[str]] = mapped_column(Text)
    is_active: Mapped[Optional[bool]] = mapped_column(Boolean)

    # Relationship
    sections: Mapped[List["Section"]] = relationship("Section", back_populates="branch")
