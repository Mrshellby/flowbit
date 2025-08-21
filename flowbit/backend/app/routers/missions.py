from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import SessionLocal
from app.core import models
from app.core.schemas import MissionCreate, MissionOut
import requests, os

router = APIRouter()
ML_URL = os.getenv("ML_URL","http://ml_service:8500")

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.post("/", response_model=MissionOut)
def create_mission(payload: MissionCreate, db: Session = Depends(get_db)):
    mission = models.Mission(**payload.model_dump())
    db.add(mission); db.commit(); db.refresh(mission)
    try:
        requests.post(f"{ML_URL}/infer", json={"mission_id": mission.id}, timeout=2)
    except Exception:
        pass
    return mission

@router.get("/", response_model=List[MissionOut])
def list_missions(db: Session = Depends(get_db)):
    return db.query(models.Mission).all()
