from pydantic import BaseModel, Field
from typing import Optional, Literal

# =========================
# REQUEST DARI FRONTEND
# =========================
class GoldPlanRequest(BaseModel):
    tujuan: str = Field(
        ...,
        description="Tujuan tabungan: nikah, haji, rumah, sekolah, atau lainnya"
    )

    tahun: int = Field(
        ...,
        gt=0,
        le=50,
        description="Durasi tabungan dalam tahun"
    )

    input_mode: Literal["preset", "custom"] = Field(
        default="preset",
        description="Mode input: preset atau custom"
    )

    nilai: Optional[float] = Field(
        None,
        gt=0,
        description="Nilai target (gram atau rupiah)"
    )

    satuan: Optional[Literal["gram", "rupiah"]] = Field(
        None,
        description="Satuan nilai input"
    )

# =========================
# RESPONSE KE FRONTEND
# =========================
class GoldPlanResponse(BaseModel):
    tujuan: str
    input_mode: str
    total_gram: float
    durasi_tahun: int
    durasi_bulan: int
    gram_per_bulan: float
    harga_emas_per_gram: float
