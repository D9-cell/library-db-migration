from db.base import SessionLocal
from db.seeders.seed_roles import seed_roles
from db.seeders.seed_permissions import seed_permissions
from db.seeders.seed_users import seed_users
from db.seeders.seed_library_structure import seed_library_structure
from db.seeders.seed_books import seed_books
from db.seeders.seed_borrow_transactions import seed_borrow_transactions
from db.seeders.seed_fines import seed_fines

def main():
    db = SessionLocal()
    try:
        seed_roles(db)
        seed_permissions(db)
        seed_users(db)
        seed_library_structure(db)
        seed_books(db)
        seed_borrow_transactions(db)
        seed_fines(db)
        print("All seeding completed successfully.")
    except Exception as e:
        print(f"Seeding failed: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()
