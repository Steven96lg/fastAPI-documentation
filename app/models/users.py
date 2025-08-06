# Los modelos definen las tablas y sus campos que se crearan en la base de datos.
# Los modelos son utilizados por SQLAlchemy para interactuar con la base de datos.

from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    last_name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String, index=True)