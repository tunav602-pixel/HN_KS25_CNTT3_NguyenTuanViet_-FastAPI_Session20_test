from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from test.database import get_db
from test.service.get_list_studen import get_list_student
from test.service.post_student import post_student
from test.schema.response_schema import StudentResponse as GenericResponse
from test.schema.student_schema import StudentCreate, StudentDetailResponse

router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/", response_model=GenericResponse[List[StudentDetailResponse]])
def get_student(db: Session = Depends(get_db)):
    items = get_list_student(db)
    return GenericResponse(
        statusCode=status.HTTP_200_OK,
        message="Lấy danh sách sinh viên thành công!",
        data=items,
        error=None,
        path="/students"
    )

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=GenericResponse[StudentDetailResponse])
def create_student(student_in: StudentCreate, db: Session = Depends(get_db)):
    created_student = post_student(db, student_in)
    return GenericResponse(
        statusCode=status.HTTP_201_CREATED,
        message="Thêm mới sinh viên thành công!",
        data=created_student,
        error=None,
        path="/students"
    )




