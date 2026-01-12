from sqlalchemy.orm import Session
from db.models import Permission, Role, RolePermission

PERMISSIONS = [
    {"code": "USER_READ", "description": "View users"},
    {"code": "USER_WRITE", "description": "Manage users"},
    {"code": "BOOK_READ", "description": "View books"},
    {"code": "BOOK_WRITE", "description": "Manage books"},
    {"code": "TRANSACTION_MANAGE", "description": "Manage borrow transactions"},
]

def seed_permissions(session: Session):
    print("Seeding permissions...")
    for perm_data in PERMISSIONS:
        perm = session.query(Permission).filter_by(code=perm_data["code"]).first()
        if not perm:
            perm = Permission(**perm_data)
            session.add(perm)
    session.commit()
    
    # Assign permissions to roles (Admin gets all, Staff gets some)
    admin_role = session.query(Role).filter_by(name="ADMIN").first()
    staff_role = session.query(Role).filter_by(name="STAFF").first()
    
    if admin_role:
        for perm in session.query(Permission).all():
            if not session.query(RolePermission).filter_by(role_id=admin_role.id, permission_id=perm.id).first():
                session.add(RolePermission(role_id=admin_role.id, permission_id=perm.id))
    
    if staff_role:
        for code in ["USER_READ", "BOOK_READ", "BOOK_WRITE", "TRANSACTION_MANAGE"]:
            perm = session.query(Permission).filter_by(code=code).first()
            if perm and not session.query(RolePermission).filter_by(role_id=staff_role.id, permission_id=perm.id).first():
                session.add(RolePermission(role_id=staff_role.id, permission_id=perm.id))

    session.commit()
    print("Permissions seeded.")
