from sqlalchemy.orm import Session, joinedload
from test.model.student_model import Students

def get_list_student(db: Session):
    list_student = db.query(Students).options(joinedload(Students.classroom)).all()
    return list_student