from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
import os

# Read strictly from environment variable
# Example: "mysql+pymysql://user:pass@localhost:3306/db_name"
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is not set")

# SQLAlchemy 2.x Engine with robustness settings
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600,  # Recycle connections every hour to prevent MySQL timeouts
    pool_size=10,
    max_overflow=20,
    echo=False
)

# Session Factory - This is a factory, not a session!
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# SQLAlchemy 2.0 Declarative Base
class Base(DeclarativeBase):
    pass
