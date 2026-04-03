from app.core.config import get_settings
from app.rag.knowledge_base import KnowledgeBase
from app.schemas.responses import MarketingChatResponse
from app.tools.api_tools import call_external_api
from app.tools.marketing_tools import (
    compliance_auto_reply,
    generate_campaign_plan,
    generate_copy,
    generate_poster_brief,
)


class MarketingAgent:
    def __init__(self, kb: KnowledgeBase) -> None:
        self.kb = kb
        self.settings = get_settings()

    def run(self, session_id: str, user_message: str) -> MarketingChatResponse:
        copy_text = generate_copy(user_message)
        poster = generate_poster_brief(user_message)
        compliance_reply, notes = compliance_auto_reply(user_message)
        plan = generate_campaign_plan(user_message)

        rag_hits = self.kb.search(f"营销 合规 {user_message}")

        external_sync = None
        if self.settings.enable_external_api and self.settings.external_api_base_url:
            external_sync = call_external_api(
                self.settings.external_api_base_url,
                {
                    "session_id": session_id,
                    "message": user_message,
                },
            )

        reply = (
            f"{compliance_reply}\n\n"
            f"【营销文案】\n{copy_text}\n\n"
            f"【活动方案】\n{plan}"
        )

        assets = {
            "marketing_copy": copy_text,
            "poster_brief": poster,
            "campaign_plan": plan,
        }
        if external_sync is not None:
            assets["external_sync"] = external_sync

        return MarketingChatResponse(
            session_id=session_id,
            reply=reply,
            generated_assets=assets,
            compliance_notes=notes,
            rag_references=[x["source"] for x in rag_hits],
        )
