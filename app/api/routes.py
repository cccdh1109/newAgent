from fastapi import APIRouter, Depends

from app.schemas.requests import ContractAnalyzeRequest, MarketingChatRequest
from app.schemas.responses import ContractAnalyzeResponse, MarketingChatResponse
from app.services.orchestrator_service import OrchestratorService, get_orchestrator_service

router = APIRouter()


@router.post("/contracts/analyze", response_model=ContractAnalyzeResponse)
def analyze_contract(
    request: ContractAnalyzeRequest,
    service: OrchestratorService = Depends(get_orchestrator_service),
) -> ContractAnalyzeResponse:
    return service.analyze_contract(request)


@router.post("/marketing/chat", response_model=MarketingChatResponse)
def marketing_chat(
    request: MarketingChatRequest,
    service: OrchestratorService = Depends(get_orchestrator_service),
) -> MarketingChatResponse:
    return service.marketing_chat(request)


@router.post("/knowledge/reindex")
def reindex_knowledge(
    service: OrchestratorService = Depends(get_orchestrator_service),
) -> dict:
    service.reindex_knowledge()
    return {"status": "reindexed"}
