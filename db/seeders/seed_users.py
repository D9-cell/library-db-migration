from sqlalchemy.orm import Session
from passlib.context import CryptContext
from faker import Faker
from db.models import User, Role, UserRole

fake = Faker()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password):
    return pwd_context.hash(password)

def seed_users(session: Session):
    print("Seeding users...")
    
    # 1 Admin
    admin_role = session.query(Role).filter_by(name="ADMIN").first()
    if not session.query(User).filter_by(username="admin").first():
        admin = User(
            username="admin",
            password_hash=get_password_hash("admin123"),
            email="admin@library.com",
            full_name="System Administrator",
            status="ACTIVE"
        )
        session.add(admin)
        session.commit() # Commit to get ID
        session.add(UserRole(user_id=admin.id, role_id=admin_role.id))
    
    # 10 Library Staff
    staff_role = session.query(Role).filter_by(name="STAFF").first()
    for i in range(1, 11):
        username = f"staff{i}"
        if not session.query(User).filter_by(username=username).first():
            user = User(
                username=username,
                password_hash=get_password_hash("password123"),
                email=f"{username}@library.com",
                full_name=fake.name(),
                status="ACTIVE"
            )
            session.add(user)
            session.commit()
            session.add(UserRole(user_id=user.id, role_id=staff_role.id))

    # 5 Teachers
    teacher_role = session.query(Role).filter_by(name="TEACHER").first()
    for i in range(1, 6):
        username = f"teacher{i}"
        if not session.query(User).filter_by(username=username).first():
            user = User(
                username=username,
                password_hash=get_password_hash("password123"),
                email=f"{username}@library.com",
                full_name=fake.name(),
                status="ACTIVE"
            )
            session.add(user)
            session.commit()
            session.add(UserRole(user_id=user.id, role_id=teacher_role.id))

    # 50 Students
    student_role = session.query(Role).filter_by(name="STUDENT").first()
    for i in range(1, 51):
        username = f"student{i}"
        if not session.query(User).filter_by(username=username).first():
            user = User(
                username=username,
                password_hash=get_password_hash("password123"),
                email=f"{username}@library.com",
                full_name=fake.name(),
                status="ACTIVE"
            )
            session.add(user)
            session.commit()
            session.add(UserRole(user_id=user.id, role_id=student_role.id))

    session.commit()
    print("Users seeded.")
