from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, crud
from ..database import get_db

router = APIRouter(prefix="/enroll", tags=["Enrollments"])

@router.post("/", response_model=schemas.Enrollment)
def create_enrollment(enroll: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    return crud.enroll_student(db, enroll)
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/lessons")
