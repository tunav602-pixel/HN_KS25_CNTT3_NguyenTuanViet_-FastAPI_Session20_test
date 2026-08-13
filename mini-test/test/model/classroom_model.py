from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from test.database import Base

class Classrooms(Base):
    __tablename__ = "classrooms"
    
    id = Column(Integer, autoincrement=True, primary_key=True, index=True)
    class_code = Column(String(50), nullable=False)
    class_name = Column(String(50), nullable=False)
    
    students = relationship("Students", back_populates="classroom")