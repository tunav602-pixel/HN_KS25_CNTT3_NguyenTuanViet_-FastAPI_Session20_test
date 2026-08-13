from fastapi import FastAPI, Depends, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from test.database import engine, Base, get_db
from test.router.student_router import router

app = FastAPI(title="Mini")
Base.metadata.create_all(bind=engine)
app.include_router(router)

@app.exception_handler(HTTPException)
async def custom_http_exception_handler(request: Request, exc: HTTPException):
    """Return error responses in the exact format required by the spec,
    without wrapping inside a 'detail' key."""
    content = exc.detail if isinstance(exc.detail, dict) else {
        "statusCode": exc.status_code,
        "message": str(exc.detail),
        "data": None,
        "error": None,
        "path": request.url.path
    }
    return JSONResponse(status_code=exc.status_code, content=content)

@app.get("/")
def get_connect(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"message": "Thành công"}