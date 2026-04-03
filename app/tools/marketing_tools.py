
def generate_copy(topic: str) -> str:
    return (
        f"【活动主题】{topic}\n"
        "亮点1：限时权益，提升客户紧迫感。\n"
        "亮点2：社群专属福利，提升互动与转化。\n"
        "行动指引：立即私信领取专属方案。"
    )


def generate_poster_brief(topic: str) -> dict:
    return {
        "title": f"{topic} 限时活动",
        "subtitle": "限时抢购｜社群专享｜到店有礼",
        "visual_elements": ["主商品图", "活动倒计时", "二维码", "品牌LOGO"],
        "cta": "扫码入群领取优惠",
    }


def compliance_auto_reply(question: str) -> tuple[str, list[str]]:
    notes = [
        "避免使用绝对化用语（如：最、第一、100%）。",
        "避免承诺保本/保收益等违规金融话术。",
        "涉及价格与权益以活动规则与合同为准。",
    ]
    reply = f"收到您的咨询：{question}。当前活动以官方发布规则为准，如需个性化报价可提供企业信息后由顾问联系。"
    return reply, notes


def generate_campaign_plan(topic: str) -> str:
    return (
        f"营销活动方案：{topic}\n"
        "1) 目标：7天内拉新+转化。\n"
        "2) 人群：存量客户、潜客、渠道伙伴。\n"
        "3) 节奏：预热(2天)-爆发(3天)-收口(2天)。\n"
        "4) 渠道：企微社群、朋友圈、公众号、落地页。\n"
        "5) 指标：点击率、入群率、线索量、成交率。"
    )
