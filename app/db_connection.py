from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from models.users import Base as UserBase
import os

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Crea las tablas si no existen
def init_db():
    UserBase.metadata.create_all(bind=engine)

# Dependencia para obtener la sesión de DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
