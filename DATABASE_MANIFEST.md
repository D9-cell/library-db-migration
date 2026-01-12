# Library Database Infrastructure Manifest

## 1. Entity-Relationship Summary

### **Users & Authentication**

- **User**: Core entity.
- **Roles**: `ADMIN`, `STAFF`, `STUDENT`, `TEACHER`.
- **Permissions**: Granular access control.
- **UserRole** & **RolePermission**: Many-to-Many link tables.

### **Library Structure**

- **LibraryBranch**: Physical locations.
- **Section**: Sub-areas within a branch (e.g., "Fiction").
- **Rack**: Physical shelves within a section.

### **Books & Inventory**

- **Book**: Metadata (ISBN, Title, Publisher). One Book has many Copies.
- **BookAuthor**: One-to-Many (Book -> Authors).
- **BookCopy**: Physical item. Linked to a `Book` and placed on a `Rack`.
  - *Index*: `(book_id, status)` for fast availability checks.

### **Circulation (Transactions)**

- **BorrowTransaction**: Links `User` and `BookCopy`. Tracks issue/return dates.
  - *Index*: `(user_id, status)` for fast user dashboard queries.
- **Reservation**: User reserves a generic `Book` (not specific copy).
- **Fine**: Generated from overdue transactions.
- **Payment**: Records settlement of fines.

### **System**

- **AuditLog**: Generic tracking of actions (`actor_id`, `action`, `entity`).
- **Notification**: User alerts.
- **SystemConfig**: Global key-value settings.

---

## 2. Enumeration Values (Standardized Strings)

These string values are used in `VARCHAR` columns. Use strict constants in your application code.

| Entity | Column | Values |
| :--- | :--- | :--- |
| **User** | `status` | `ACTIVE`, `INACTIVE`, `SUSPENDED` |
| **BookCopy** | `status` | `AVAILABLE`, `ISSUED`, `LOST`, `MAINTENANCE` |
| **BorrowTransaction** | `status` | `ISSUED`, `RETURNED`, `OVERDUE` |
| **Reservation** | `status` | `PENDING`, `FULFILLED`, `CANCELLED` |
| **Fine** | `status` | `PAID`, `UNPAID` |
| **Payment** | `mode` | `CASH`, `CARD`, `ONLINE` |
| **Payment** | `status` | `COMPLETED`, `FAILED` |
| **Notification** | `status` | `UNREAD`, `READ` |

---

## 3. Operational Commands (Ubuntu/Linux)

Run these commands from the project root (`library-db-migration/`).

### **Initialization**

```bash
# 1. Install dependencies
uv sync
```

### **Migration**

```bash
# Apply all migrations (creates tables)
uv run migrate
```

### **Seeding**

```bash
# Populate initial data (idempotent)
uv run seed
```

### **Resetting (Dev Only)**

To wipe and restart:

```bash
uv run alembic downgrade base
uv run migrate
uv run seed
```

---

## 4. FastAPI Integration Guide

This module is designed to be installed/submoduled into your FastAPI service.

### **1. Dependency Injection**

Do not redefine the database connection. Import it effectively.

```python
# app/dependencies.py
from library_db_migration.db.base import SessionLocal
from typing import Generator

def get_db() -> Generator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### **2. Using Models**

Import models directly from the centralized package to ensure schema consistency.

```python
# app/routers/books.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from library_db_migration.db.models import Book, BookCopy
from app.dependencies import get_db

router = APIRouter()

@router.get("/books/{book_id}")
def get_book_details(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book
```

### **3. Why this architecture?**

- **Separation of Concerns**: Your DB Schema is versioned separately from your API logic.
- **Reusability**: The same DB module can be used by an Admin Dashboard, a Background Worker, and the Main API.
- **Consistency**: All services use the exact same SQLAlchemy models and types.
