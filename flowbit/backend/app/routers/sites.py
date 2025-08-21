from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import SessionLocal
from app.core import models
from app.core.schemas import SiteCreate, SiteOut

router = APIRouter()
def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.post("/", response_model=SiteOut)
def create_site(payload: SiteCreate, db: Session = Depends(get_db)):
    site = models.Site(**payload.model_dump())
    db.add(site); db.commit(); db.refresh(site)
    return site

@router.get("/", response_model=List[SiteOut])
def list_sites(db: Session = Depends(get_db)):
    return db.query(models.Site).all()
