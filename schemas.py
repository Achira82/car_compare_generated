
from pydantic import BaseModel, Field
from typing import List, Optional, Literal, Dict

class VehicleKey(BaseModel):
    year: int
    make: str
    model: str
    trim: Optional[str] = None
    body_style: Optional[str] = None

class VehicleSpecs(BaseModel):
    key: VehicleKey
    engine: Optional[str] = None
    power_hp: Optional[float] = None
    torque_nm: Optional[float] = None
    transmission: Optional[str] = None
    drivetrain: Optional[str] = None
    fuel_type: Optional[str] = None
    economy_km_per_l: Optional[float] = None
    dimensions_mm: Optional[Dict[str, float]] = None
    weight_kg: Optional[float] = None
    cargo_l: Optional[float] = None
    safety: Optional[Dict[str, str]] = None
    features: Optional[Dict[str, str]] = None

class Listing(BaseModel):
    site: Literal["ikman.lk","riyasewana.com","patpat.lk","other"]
    title: str
    url: str
    price_lkr: Optional[int] = None
    year: Optional[int] = None
    make: Optional[str] = None
    model: Optional[str] = None
    mileage_km: Optional[int] = None
    location: Optional[str] = None
    posted_at: Optional[str] = None

class ComparisonScore(BaseModel):
    category: str
    a_score: float
    b_score: float
    rationale: str

class FinalOutput(BaseModel):
    vehicle_a: VehicleSpecs
    vehicle_b: VehicleSpecs
    comparison: List[ComparisonScore]
    overall_winner: Literal["A","B","Tie"]
    listings_a: List[Listing]
    listings_b: List[Listing]
    summary_markdown: str
