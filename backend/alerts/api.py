from fastapi import APIRouter
from backend.alerts.rules import cek_alert

router = APIRouter()

@router.get("/alerts")
def alert_status():
    return {
        "alert": cek_alert()
    }
