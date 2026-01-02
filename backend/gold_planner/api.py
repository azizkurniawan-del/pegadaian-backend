from fastapi import APIRouter, HTTPException
from backend.gold_planner.planner import hitung_target
from backend.gold_planner.forecast import forecast_30_hari
from backend.gold_planner.recommendation import rekomendasi_tren
from backend.gold_planner.schemas import GoldPlanRequest, GoldPlanResponse

router = APIRouter()

# =====================================================
# ENDPOINT UTAMA — GOLD PLANNER
# =====================================================
@router.post(
    "/plan",
    response_model=GoldPlanResponse,
    summary="Membuat rencana tabungan emas",
    description="Mendukung input preset atau custom (gram / rupiah)"
)
def create_gold_plan(data: GoldPlanRequest):
    hasil = hitung_target(
        tujuan=data.tujuan,
        tahun=data.tahun,
        input_mode=data.input_mode,
        nilai=data.nilai,
        satuan=data.satuan
    )

    # Tangani error dari planner
    if "error" in hasil:
        raise HTTPException(status_code=400, detail=hasil["error"])

    return hasil

# =====================================================
# ENDPOINT PENDUKUNG
# =====================================================
@router.get("/forecast")
def forecast_gold_price():
    return forecast_30_hari()

@router.get("/recommendation")
def gold_recommendation():
    return rekomendasi_tren()

@router.get("/insight")
def gold_insight():
    return {
        "forecast": forecast_30_hari(),
        "recommendation": rekomendasi_tren()
    }
