from fastapi import FastAPI
from pydantic import BaseModel, Field


class AppointmentFeatures(BaseModel):
    age: int = Field(ge=0, le=120)
    days_until_appointment: int = Field(ge=0)
    previous_no_shows: int = Field(ge=0)
    reminder_sent: bool
    distance_miles: float = Field(ge=0)


class RiskResponse(BaseModel):
    risk_score: float
    risk_band: str
    reasons: list[str]


def score_no_show_risk(features: AppointmentFeatures) -> RiskResponse:
    """Transparent baseline score; replace with a trained model in production."""
    score = 0.08
    reasons: list[str] = []

    if features.previous_no_shows:
        increase = min(features.previous_no_shows * 0.14, 0.42)
        score += increase
        reasons.append("previous no-show history")
    if features.days_until_appointment >= 14:
        score += 0.12
        reasons.append("appointment booked far in advance")
    if not features.reminder_sent:
        score += 0.10
        reasons.append("no reminder sent")
    if features.distance_miles >= 15:
        score += 0.08
        reasons.append("long travel distance")
    if features.age < 30:
        score += 0.04
        reasons.append("younger patient group")

    score = round(min(score, 0.95), 3)
    band = "high" if score >= 0.50 else "medium" if score >= 0.28 else "low"
    return RiskResponse(risk_score=score, risk_band=band, reasons=reasons)


app = FastAPI(title="Healthcare No-Show Risk API", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/predict/no-show", response_model=RiskResponse)
def predict_no_show(features: AppointmentFeatures) -> RiskResponse:
    return score_no_show_risk(features)
