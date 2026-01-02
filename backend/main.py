from fastapi import FastAPI

from backend.gold_planner.api import router as gold_router
from backend.alerts.api import router as alert_router

app = FastAPI(
    title="Pegadaian Digital AI API",
    description="Backend sistem perencanaan emas berbasis AI",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "Pegadaian Digital AI API berjalan"}

# =========================
# ROUTER MODULAR
# =========================
app.include_router(
    gold_router,
    prefix="/gold",
    tags=["Gold Planner"]
)

app.include_router(
    alert_router,
    prefix="/alerts",
    tags=["Alerts"]
)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
