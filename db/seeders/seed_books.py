from sqlalchemy.orm import Session
from faker import Faker
import random
from db.models import Book, BookAuthor, BookCopy, Rack

fake = Faker()

def seed_books(session: Session):
    print("Seeding books...")
    
    count = session.query(Book).count()
    if count >= 100:
        print("Books already seeded.")
        return

    racks = session.query(Rack).all()
    if not racks:
        print("No racks found. Cannot seed books.")
        return

    for _ in range(100 - count):
        book = Book(
            isbn=fake.isbn13(),
            title=fake.catch_phrase(),
            publisher=fake.company(),
            edition=f"{random.randint(1, 5)}th Edition",
            category=random.choice(["Fiction", "Science", "History", "Tech"]),
            language="English"
        )
        session.add(book)
        session.commit()

        # Authors
        session.add(BookAuthor(book_id=book.id, author_name=fake.name()))
        if random.choice([True, False]):
            session.add(BookAuthor(book_id=book.id, author_name=fake.name()))
        
        # Copies
        num_copies = random.randint(3, 5)
        for i in range(num_copies):
            rack = random.choice(racks)
            copy = BookCopy(
                book_id=book.id,
                rack_id=rack.id,
                barcode=f"{book.isbn}-{i+1}",
                status="AVAILABLE"
            )
            session.add(copy)
    
    session.commit()
    print("Books and copies seeded.")
