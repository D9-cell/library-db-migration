from sqlalchemy.orm import Session
from faker import Faker
import random
from db.models import BorrowTransaction, Fine, Payment, User, Role

fake = Faker()

def seed_fines(session: Session):
    print("Seeding fines...")
    
    if session.query(Fine).count() > 0:
        print("Fines already exist.")
        return

    # Find overdue or returned-late transactions (simplification: just pick random returned ones for demo)
    # Ideally calculate based on dates, but for seeding we can force it.
    
    # Get some returned transactions to attach fines to
    returned_txs = session.query(BorrowTransaction).filter_by(status="RETURNED").limit(10).all()
    
    staff_role = session.query(Role).filter_by(name="STAFF").first()
    staff = session.query(User).join(User.roles).filter(Role.id == staff_role.id).all()

    for tx in returned_txs:
        if random.choice([True, False]):
            amount = random.randint(10, 100)
            fine = Fine(
                borrow_transaction_id=tx.id,
                user_id=tx.user_id,
                amount=amount,
                reason="Late return",
                status="PAID" if random.choice([True, False]) else "UNPAID"
            )
            session.add(fine)
            session.flush() # get id

            if fine.status == "PAID":
                payment = Payment(
                    fine_id=fine.id,
                    amount=amount,
                    mode="CASH",
                    status="COMPLETED",
                    paid_at=fake.date_time_between(start_date="-5d", end_date="now")
                )
                session.add(payment)
    
    session.commit()
    print("Fines seeded.")
