from sqlalchemy.orm import Session
from db.models import Role

ROLES = [
    {"name": "ADMIN", "description": "Administrator with full access"},
    {"name": "STAFF", "description": "Library staff member"},
    {"name": "STUDENT", "description": "Student member"},
    {"name": "TEACHER", "description": "Teacher member"},
]

def seed_roles(session: Session):
    print("Seeding roles...")
    for role_data in ROLES:
        role = session.query(Role).filter_by(name=role_data["name"]).first()
        if not role:
            role = Role(**role_data)
            session.add(role)
    session.commit()
    print("Roles seeded.")
