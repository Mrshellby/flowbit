from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import SessionLocal
from app.core import models
from app.core.schemas import AnomalyOut

router = APIRouter()
def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@router.get("/", response_model=List[AnomalyOut])
def list_anomalies(mission_id: int | None = None, db: Session = Depends(get_db)):
    q = db.query(models.Anomaly)
    if mission_id:
        q = q.filter(models.Anomaly.mission_id == mission_id)
    return q.all()
