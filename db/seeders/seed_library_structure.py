from sqlalchemy.orm import Session
from db.models import LibraryBranch, Section, Rack

def seed_library_structure(session: Session):
    print("Seeding library structure...")
    
    branch = session.query(LibraryBranch).filter_by(name="Central Library").first()
    if not branch:
        branch = LibraryBranch(name="Central Library", address="123 Main St", is_active=True)
        session.add(branch)
        session.commit()
    
    sections = ["Fiction", "Non-Fiction", "Science", "History"]
    for sec_name in sections:
        section = session.query(Section).filter_by(branch_id=branch.id, name=sec_name).first()
        if not section:
            section = Section(branch_id=branch.id, name=sec_name)
            session.add(section)
            session.commit()
            
            # Create Racks
            for i in range(1, 6): # 5 racks per section
                code = f"{sec_name[:3].upper()}-{i:02d}"
                if not session.query(Rack).filter_by(section_id=section.id, code=code).first():
                    session.add(Rack(section_id=section.id, code=code))
    
    session.commit()
    print("Library structure seeded.")
