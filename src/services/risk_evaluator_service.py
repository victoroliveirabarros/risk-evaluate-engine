from typing import List, Dict
from src.schemas.operation_schema import OperationSchema
from src.schemas.risk_schema import RiskResultSchema
from src.rules.risk_rules import RiskRules

LEVEL_MAP = {0: "Baixo", 1: "Médio", 2: "Alto", 3: "Crítico"}

class RiskEvaluatorService:
    def __init__(self, rule_engine: RiskRules):
        self.rule_engine = rule_engine

    async def evaluate_rules(self, op: OperationSchema) -> RiskResultSchema:
        attributes = {
            "cargo_type": op.cargo_type,
            "total_distancy_km": op.total_distancy_km,
            "total_cargo_value": op.total_cargo_value,
            "has_insurance": op.has_insurance,
            "traffic_accident_year_history": op.traffic_accident_year_history,
            "route_weather_forecas": op.route_weather_forecas,
        }
        result = await self.rule_engine.evaluate_rules(attributes)
        return RiskResultSchema(
            operation_id=op.operation_id,
            final_risk_score=result["risk_level"],
            reasons=result["reasons"],
            recommendations=result["recommendations"]
        )
