from typing import List, Optional
from sqlalchemy import BigInteger, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class Rack(Base):
    __tablename__ = "racks"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    section_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("sections.id"))
    code: Mapped[Optional[str]] = mapped_column(String(50))

    # Relationships
    section: Mapped["Section"] = relationship("Section", back_populates="racks")
    book_copies: Mapped[List["BookCopy"]] = relationship("BookCopy", back_populates="rack")
