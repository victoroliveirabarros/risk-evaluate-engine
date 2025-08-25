from typing import Dict, Any
from src.ports.rule_engine_port import RuleEnginePort
from src.rules.risk_rules import RiskRules


class RuleEngineAdapter(RuleEnginePort):
    async def evaluate_rules(self, attributes: Dict[str, Any]) -> Dict[str, Any]:
        return RiskRules.evaluate_rules(attributes)
