from typing import List
from pydantic import BaseModel


class RiskResultSchema(BaseModel):
    final_risk_score: str
    reasons: List[str]
    recommendations: List[str]
