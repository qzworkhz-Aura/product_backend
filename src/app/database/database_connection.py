from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.engine import create_engine
from app.core.connection import settings

engine = create_engine(settings.database_url, pool_pre_ping=True)

Base = declarative_base()

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()