from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from test.database import Base

class Students(Base):
    __tablename__ = "students"
    
    id = Column(Integer, autoincrement=True, primary_key=True, index=True)
    student_code = Column(String(50), nullable=False)
    full_name = Column(String(50), nullable=False)
    email = Column(String(50), nullable=False)
    class_id = Column(Integer, ForeignKey("classrooms.id"), nullable=False)

    classroom = relationship("Classrooms", back_populates="students")