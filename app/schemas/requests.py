from pydantic import BaseModel, Field


class ContractAnalyzeRequest(BaseModel):
    contract_text: str = Field(..., description="合同全文")
    start_date: str | None = Field(default=None, description="付款计划起始日期 YYYY-MM-DD")


class MarketingChatRequest(BaseModel):
    session_id: str
    user_message: str
