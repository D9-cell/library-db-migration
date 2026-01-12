from typing import List, Optional
from datetime import datetime
from sqlalchemy import BigInteger, String, TIMESTAMP, ForeignKey, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class BorrowTransaction(Base):
    __tablename__ = "borrow_transactions"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id"))
    book_copy_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("book_copies.id"))
    issued_at: Mapped[Optional[datetime]] = mapped_column(TIMESTAMP)
    due_date: Mapped[Optional[datetime]] = mapped_column(TIMESTAMP)
    returned_at: Mapped[Optional[datetime]] = mapped_column(TIMESTAMP)
    status: Mapped[Optional[str]] = mapped_column(String(20))
    issued_by: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id"))
    received_by: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("users.id"))

    # Relationships
    user: Mapped["User"] = relationship("User", foreign_keys=[user_id])
    book_copy: Mapped["BookCopy"] = relationship("BookCopy", back_populates="transactions")
    issuer: Mapped["User"] = relationship("User", foreign_keys=[issued_by])
    receiver: Mapped[Optional["User"]] = relationship("User", foreign_keys=[received_by])
    fines: Mapped[List["Fine"]] = relationship("Fine", back_populates="transaction")

    # Indices
    __table_args__ = (
        Index("idx_borrow_tx_user_status", "user_id", "status"),
    )
