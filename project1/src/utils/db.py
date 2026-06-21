from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, DeclarativeBase
from src.utils.settings import settings

# Base = declarative_base()       #all models will inherit from this

class Base(DeclarativeBase):
    pass

engine = create_engine(url=settings.DB_CONNECTION)

LocalSession = sessionmaker(bind=engine)

def get_db():
    session = LocalSession()
    try:
        yield session
    finally:
        session.close()

