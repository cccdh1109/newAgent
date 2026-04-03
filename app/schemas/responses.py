from pydantic import BaseModel


class PaymentItem(BaseModel):
    term: int
    due_date: str
    amount: float


class ContractAnalyzeResponse(BaseModel):
    contract_type: str
    parties: list[str]
    payment_method: str
    key_points: list[str]
    payment_schedule: list[PaymentItem]
    rag_references: list[str]


class MarketingChatResponse(BaseModel):
    session_id: str
    reply: str
    generated_assets: dict
    compliance_notes: list[str]
    rag_references: list[str]
