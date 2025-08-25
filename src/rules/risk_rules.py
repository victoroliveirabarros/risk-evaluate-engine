# src/core/rules/risk_rules.py
from typing import Dict, List, Any
from src.enums.enums import CargoTypeEnum, WeatherConditionEnum


class RiskRules:
    """
    Classe que centraliza todas as regras de avaliação de risco
    e gera recomendações automáticas.
    """

    RISK_LEVELS = ["low", "medium", "high", "critical"]

    @classmethod
    def evaluate_rules(cls, attributes: Dict[str, Any]) -> Dict[str, Any]:
        """
        Recebe atributos da operação e retorna:
        - risk_level: str
        - reasons: list[str]
        - recommendations: list[str]
        """
        risk_index = 0  # começa como "low"
        reasons: List[str] = []
        recommendations: List[str] = []

        # --- Extrai atributos ---
        cargo_type = attributes.get("cargo_type", "")
        total_distancy_km = attributes.get("total_distancy_km", 0)
        total_cargo_value = attributes.get("total_cargo_value", 0)
        has_insurance = attributes.get("has_insurance", True)
        traffic_accidents = attributes.get("traffic_accident_year_history", 0)
        weather = attributes.get("route_weather_forecas", "")

        # --- Regra 1: Tipo de Carga ---
        if cargo_type == CargoTypeEnum.PERIGOSA:
            risk_index = max(risk_index, 2)
            reasons.append("Carga perigosa")
            recommendations.append("Revisar transporte especializado e treinamento")
        elif cargo_type == CargoTypeEnum.PERECIVEL and total_distancy_km > 300:
            risk_index = max(risk_index, 1)
            reasons.append("Alimento perecível com rota longa")
            recommendations.append("Verificar refrigeração e tempo de entrega")
        elif cargo_type == CargoTypeEnum.ELETRONICO and total_cargo_value > 50000:
            risk_index = max(risk_index, 1)
            reasons.append("Eletrônico de alto valor")
            recommendations.append("Considerar seguro adicional e escolta se necessário")

        # --- Regra 2: Condições Climáticas ---
        if weather in [WeatherConditionEnum.CHUVA_FORTE, WeatherConditionEnum.NEVE_GELO]:
            risk_index = min(risk_index + 1, 3)
            reasons.append(f"Condição climática crítica: {weather}")
            recommendations.append("Reavaliar rota devido às condições climáticas")

        # --- Regra 3: Histórico da transportadora ---
        if traffic_accidents > 10:
            risk_index = max(risk_index, 3)
            reasons.append("Histórico de acidentes muito alto")
            recommendations.append("Inspecionar veículo da transportadora e treinamento de motoristas")
        elif traffic_accidents > 5:
            risk_index = max(risk_index, 2)
            reasons.append("Histórico de acidentes alto")
            recommendations.append("Acompanhar transporte de perto")

        # --- Regra 4: Seguro e valor da carga ---
        if total_cargo_value > 200000 and not has_insurance:
            risk_index = 3
            reasons.append("Carga alta sem seguro (crítico)")
            recommendations.append("Contratar seguro obrigatório antes do transporte")

        return {
            "risk_level": cls.RISK_LEVELS[risk_index],
            "reasons": reasons,
            "recommendations": recommendations
        }
