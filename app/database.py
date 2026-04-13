from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/pms"

engine = create_engine(
    DATABASE_URL,
    pool_size=20,          # increase from default 5
    max_overflow=20,       # increase from default 10
    pool_timeout=60,       # wait longer before raising TimeoutError
    pool_recycle=1800,     # recycle connections every 30 min (prevents stale connections)
    pool_pre_ping=True,    # test connection health before using it
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()