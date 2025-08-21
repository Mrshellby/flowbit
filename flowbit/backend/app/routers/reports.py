from fastapi import APIRouter
router = APIRouter()
@router.post("/generate")
def generate_report(mission_id: int):
    return {"status":"queued","mission_id":mission_id}
