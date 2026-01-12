from sqlalchemy.orm import Session
from faker import Faker
import random
from datetime import datetime, timedelta
from db.models import BorrowTransaction, User, BookCopy, Role

fake = Faker()

def seed_borrow_transactions(session: Session):
    print("Seeding borrow transactions...")
    
    if session.query(BorrowTransaction).count() > 0:
        print("Transactions already exist.")
        return

    # Get students and staff
    student_role = session.query(Role).filter_by(name="STUDENT").first()
    students = session.query(User).join(User.roles).filter(Role.id == student_role.id).all()
    
    staff_role = session.query(Role).filter_by(name="STAFF").first()
    staff = session.query(User).join(User.roles).filter(Role.id == staff_role.id).all()
    
    copies = session.query(BookCopy).filter_by(status="AVAILABLE").limit(50).all()
    
    if not students or not copies or not staff:
        print("Not enough data to seed transactions.")
        return

    for i in range(len(copies)):
        student = random.choice(students)
        copy = copies[i]
        issuer = random.choice(staff)
        
        # 1. Returned transaction (Past)
        if i % 3 == 0:
            issued_at = fake.date_time_between(start_date="-30d", end_date="-15d")
            due_date = issued_at + timedelta(days=14)
            returned_at = fake.date_time_between(start_date=issued_at, end_date=due_date)
            
            tx = BorrowTransaction(
                user_id=student.id,
                book_copy_id=copy.id,
                issued_at=issued_at,
                due_date=due_date,
                returned_at=returned_at,
                status="RETURNED",
                issued_by=issuer.id,
                received_by=random.choice(staff).id
            )
            session.add(tx)
        
        # 2. Issued transaction (Active)
        elif i % 3 == 1:
            issued_at = fake.date_time_between(start_date="-7d", end_date="now")
            due_date = issued_at + timedelta(days=14)
            
            tx = BorrowTransaction(
                user_id=student.id,
                book_copy_id=copy.id,
                issued_at=issued_at,
                due_date=due_date,
                status="ISSUED",
                issued_by=issuer.id
            )
            session.add(tx)
            copy.status = "ISSUED" # Update copy status
            
        # 3. Overdue transaction (Active but late)
        else:
            issued_at = fake.date_time_between(start_date="-30d", end_date="-20d")
            due_date = issued_at + timedelta(days=14)
            
            tx = BorrowTransaction(
                user_id=student.id,
                book_copy_id=copy.id,
                issued_at=issued_at,
                due_date=due_date,
                status="OVERDUE",
                issued_by=issuer.id
            )
            session.add(tx)
            copy.status = "ISSUED"

    session.commit()
    print("Transactions seeded.")
