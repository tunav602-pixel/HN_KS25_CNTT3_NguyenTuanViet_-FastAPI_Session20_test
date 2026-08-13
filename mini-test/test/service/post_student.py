from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status
from test.model.student_model import Students
from test.model.classroom_model import Classrooms
from test.schema.student_schema import StudentCreate

def post_student(db: Session, student_data: StudentCreate):
    classroom = db.query(Classrooms).filter(Classrooms.id == student_data.class_id).first()
    if not classroom:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "statusCode": 404,
                "message": "Không tìm thấy lớp học!",
                "data": None,
                "error": "ERR-CLASS-01",
                "path": "/students"
            }
        )

    existing_student = db.query(Students).filter(Students.student_code == student_data.student_code).first()
    if existing_student:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "statusCode": 400,
                "message": "Mã sinh viên đã tồn tại!",
                "data": None,
                "error": "ERR-STUDENT-01",
                "path": "/students"
            }
        )

    new_student = Students(
        student_code=student_data.student_code,
        full_name=student_data.full_name,
        email=student_data.email,
        class_id=student_data.class_id
    )
    
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    
    result = db.query(Students).options(joinedload(Students.classroom)).filter(Students.id == new_student.id).first()
    return result