from typing import List, Optional
from decimal import Decimal
from datetime import datetime
from sqlalchemy import BigInteger, String, ForeignKey, TIMESTAMP, text, DECIMAL, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db.base import Base

class Fine(Base):
    __tablename__ = "fines"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    borrow_transaction_id: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("borrow_transactions.id"))
    user_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("users.id"))
    amount: Mapped[Decimal] = mapped_column(DECIMAL(10, 2))
    reason: Mapped[Optional[str]] = mapped_column(Text)
    status: Mapped[Optional[str]] = mapped_column(String(20))
    created_at: Mapped[datetime] = mapped_column(TIMESTAMP, server_default=text("CURRENT_TIMESTAMP"))
    waived_by: Mapped[Optional[int]] = mapped_column(BigInteger, ForeignKey("users.id"))

    # Relationships
    transaction: Mapped[Optional["BorrowTransaction"]] = relationship("BorrowTransaction", back_populates="fines")
    user: Mapped["User"] = relationship("User", foreign_keys=[user_id])
    waiver: Mapped[Optional["User"]] = relationship("User", foreign_keys=[waived_by])
    payments: Mapped[List["Payment"]] = relationship("Payment", back_populates="fine")
