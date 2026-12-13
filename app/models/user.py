from sqlalchemy.orm import relationship
from app.core.database import Base
from sqlalchemy import Column, DateTime, Integer, String, func
class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,index=True,nullable=False)
    email=Column(String,index=True,unique=True,nullable=False)
    password=Column(String,nullable=False)
    created_at=Column(server_default=func.now())

expenses=relationship("Expense",back_populates="owner")
