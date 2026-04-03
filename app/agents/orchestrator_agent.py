from app.agents.contract_agent import ContractAgent
from app.agents.marketing_agent import MarketingAgent
from app.rag.knowledge_base import KnowledgeBase


class OrchestratorAgent:
    def __init__(self) -> None:
        self.kb = KnowledgeBase()
        self.contract_agent = ContractAgent(self.kb)
        self.marketing_agent = MarketingAgent(self.kb)

    def reindex_knowledge(self) -> None:
        self.kb.reindex()
