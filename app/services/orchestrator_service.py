from functools import lru_cache

from app.agents.orchestrator_agent import OrchestratorAgent
from app.schemas.requests import ContractAnalyzeRequest, MarketingChatRequest
from app.schemas.responses import ContractAnalyzeResponse, MarketingChatResponse


class OrchestratorService:
    def __init__(self) -> None:
        self.orchestrator = OrchestratorAgent()

    def analyze_contract(self, request: ContractAnalyzeRequest) -> ContractAnalyzeResponse:
        return self.orchestrator.contract_agent.run(
            request.contract_text,
            start_date=request.start_date,
        )

    def marketing_chat(self, request: MarketingChatRequest) -> MarketingChatResponse:
        return self.orchestrator.marketing_agent.run(request.session_id, request.user_message)

    def reindex_knowledge(self) -> None:
        self.orchestrator.reindex_knowledge()


@lru_cache
def get_orchestrator_service() -> OrchestratorService:
    return OrchestratorService()
