from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import schemas, crud
from app.database import get_db

router = APIRouter(prefix="/forum")

@router.post("/", response_model=schemas.Forum)
def create_message(forum: schemas.ForumCreate, db: Session = Depends(get_db)):
    return crud.create_forum_message(db, forum)
