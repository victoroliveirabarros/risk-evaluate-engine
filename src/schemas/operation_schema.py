from pydantic import BaseModel

class OperationSchema(BaseModel):
    operation_id: str
    origin: str
    destiny: str
    total_distancy_km: int
    cargo_type: str
    total_cargo_value: float
    traffic_accident_year_history: int
    route_weather_forecas: str
    has_insurance: bool
