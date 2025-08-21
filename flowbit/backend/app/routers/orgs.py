from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.core import models
from app.core.schemas import OrgCreate, OrgOut

router = APIRouter()
def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.post("/", response_model=OrgOut)
def create_org(payload: OrgCreate, db: Session = Depends(get_db)):
    org = models.Organization(name=payload.name)
    db.add(org); db.commit(); db.refresh(org)
    return org
