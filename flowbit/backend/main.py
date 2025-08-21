from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, orgs, sites, missions, anomalies, reports
from app.core import __init__ as core_init

app = FastAPI(title="Flowbit API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
def on_startup():
    try:
        core_init.init_db()
    except Exception as e:
        print("DB init error:", e)

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(orgs.router, prefix="/orgs", tags=["orgs"])
app.include_router(sites.router, prefix="/sites", tags=["sites"])
app.include_router(missions.router, prefix="/missions", tags=["missions"])
app.include_router(anomalies.router, prefix="/anomalies", tags=["anomalies"])
app.include_router(reports.router, prefix="/reports", tags=["reports"])
