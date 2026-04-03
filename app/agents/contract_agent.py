from app.rag.knowledge_base import KnowledgeBase
from app.schemas.responses import ContractAnalyzeResponse, PaymentItem
from app.tools.contract_tools import (
    classify_contract,
    extract_parties,
    extract_payment_method,
    extract_total_amount,
    generate_payment_schedule,
    summarize_key_points,
)


class ContractAgent:
    def __init__(self, kb: KnowledgeBase) -> None:
        self.kb = kb

    def run(self, contract_text: str, start_date: str | None = None) -> ContractAnalyzeResponse:
        contract_type = classify_contract(contract_text)
        parties = extract_parties(contract_text)
        payment_method = extract_payment_method(contract_text)
        total_amount = extract_total_amount(contract_text)
        payment_schedule = generate_payment_schedule(total_amount, start_date=start_date, terms=3)
        key_points = summarize_key_points(contract_text)
        rag_hits = self.kb.search(f"{contract_type} 付款方式 风险条款")
        return ContractAnalyzeResponse(
            contract_type=contract_type,
            parties=parties,
            payment_method=payment_method,
            key_points=key_points,
            payment_schedule=[PaymentItem(**x) for x in payment_schedule],
            rag_references=[x["source"] for x in rag_hits],
        )
