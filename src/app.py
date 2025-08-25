from fastapi import FastAPI
from src.rest import init_routes
from src.adapters.rule_engine_adapter import RuleEngineAdapter
from src.services.risk_evaluator_service import RiskEvaluatorService

# Cria adapter in-memory e service
rule_engine = RuleEngineAdapter()
service = RiskEvaluatorService(rule_engine)

async def lifespan(app: FastAPI):
    # Startup
    app.state.risk_service = service
    yield
    # Shutdown (nenhuma ação necessária no in-memory)

def create_app() -> FastAPI:
    app = FastAPI(
        title="Risk API",
        description="Serviço de avaliação de risco",
        lifespan=lifespan,
    )
    init_routes(app)
    return app


app = create_app()
