from typing import List, Optional
from sqlalchemy import BigInteger, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class Section(Base):
    __tablename__ = "sections"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    branch_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("library_branches.id"))
    name: Mapped[Optional[str]] = mapped_column(String(100))

    # Relationships
    branch: Mapped["LibraryBranch"] = relationship("LibraryBranch", back_populates="sections")
    racks: Mapped[List["Rack"]] = relationship("Rack", back_populates="section")
