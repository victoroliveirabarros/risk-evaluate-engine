from abc import ABC, abstractmethod
from typing import Any, List, Dict
from src.schemas.operation_schema import OperationSchema

class RuleEnginePort(ABC):
    @abstractmethod
    async def evaluate_rules(self, operation: OperationSchema) -> List[Dict[str, Any]]:
        """
        Avalia as regras configuradas e retorna lista de resultados disparados.
        Cada item é um dict com {op, level/delta, reason, recommendations}.
        """
