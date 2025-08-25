from fastapi import FastAPI, Request
from src.schemas.operation_schema import OperationSchema
from src.schemas.risk_schema import RiskResultSchema

def init_routes(app: FastAPI):

    @app.post("/risk/evaluate", response_model=RiskResultSchema)
    async def evaluate(op: OperationSchema, request: Request):
        service = request.app.state.risk_service
        return await service.evaluate_rules(op)
