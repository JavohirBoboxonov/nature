from sqlalchemy import Column, Integer, String
from pydantic import BaseModel
from .database import Base

class UserDB(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)

class UserSchema(BaseModel):
    name: str
    email: str

    class Config:
        orm_mode = True