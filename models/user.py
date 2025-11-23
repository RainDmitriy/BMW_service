from sqlalchemy import Column, Integer, String, Text
from database import Base

class User(Base):
    __tablename__ = "users"
    __table_args__ = {"schema": "private"}

    user_id = Column(Integer, primary_key=True, index=True)
    user_phone = Column(String(15), unique=True, nullable=False)
    user_role = Column(String(50), nullable=False, default="guest")
    user_hash = Column(Text, nullable=False)
