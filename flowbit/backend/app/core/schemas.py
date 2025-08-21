from pydantic import BaseModel
from typing import List

class OrgCreate(BaseModel):
    name: str

class OrgOut(BaseModel):
    id: int; name: str
    class Config: from_attributes = True

class SiteCreate(BaseModel):
    org_id: int; name: str; site_type: str; lat: float; lon: float

class SiteOut(SiteCreate):
    id: int
    class Config: from_attributes = True

class MissionCreate(BaseModel):
    site_id: int; mission_type: str

class MissionOut(MissionCreate):
    id: int; status: str
    class Config: from_attributes = True

class AnomalyOut(BaseModel):
    id: int; mission_id: int; kind: str; severity: str; lat: float; lon: float; details: str
    class Config: from_attributes = True
