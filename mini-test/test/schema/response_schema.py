from pydantic import BaseModel
from typing import Optional, Any, Generic, TypeVar

T = TypeVar("T")

class StudentResponse(BaseModel, Generic[T]):
    statusCode: int 
    message: str
    data: Optional[T] = None
    error: Optional[Any] = None
    path: str

    class Config:
        from_attributes = True