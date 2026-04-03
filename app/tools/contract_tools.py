import re
from datetime import datetime, timedelta

CONTRACT_TYPES = {
    "销售合同": ["销售", "购销", "货款", "交付"],
    "采购合同": ["采购", "供货", "采购方", "验收"],
    "租赁合同": ["租赁", "租金", "出租", "承租"],
    "贷款合同": ["贷款", "借款", "利率", "还款"],
}


def classify_contract(contract_text: str) -> str:
    scores: dict[str, int] = {}
    for ctype, keywords in CONTRACT_TYPES.items():
        scores[ctype] = sum(contract_text.count(keyword) for keyword in keywords)
    return max(scores, key=scores.get) if any(scores.values()) else "销售合同"


def extract_parties(contract_text: str) -> list[str]:
    names = re.findall(r"(?:甲方|乙方|丙方)[:：]\s*([^。；\n]+)", contract_text)
    deduped = []
    for n in names:
        if n not in deduped:
            deduped.append(n.strip())
    return deduped[:3]


def extract_payment_method(contract_text: str) -> str:
    methods = ["分期付款", "一次性付款", "按月支付", "银行转账", "现金支付"]
    for m in methods:
        if m in contract_text:
            return m
    return "分期付款"


def extract_total_amount(contract_text: str) -> float:
    m = re.search(r"(\d+(?:\.\d+)?)\s*元", contract_text)
    if m:
        return float(m.group(1))
    return 100000.0


def generate_payment_schedule(total_amount: float, start_date: str | None = None, terms: int = 3) -> list[dict]:
    if start_date:
        start = datetime.strptime(start_date, "%Y-%m-%d")
    else:
        start = datetime.utcnow()
    each = round(total_amount / terms, 2)
    schedule = []
    for idx in range(terms):
        schedule.append(
            {
                "term": idx + 1,
                "due_date": (start + timedelta(days=30 * (idx + 1))).strftime("%Y-%m-%d"),
                "amount": each,
            }
        )
    return schedule


def summarize_key_points(contract_text: str) -> list[str]:
    points = []
    for key in ["交付", "验收", "违约", "争议解决", "保密", "发票", "售后"]:
        if key in contract_text:
            points.append(f"包含{key}条款")
    if not points:
        points.append("建议补充违约责任与争议解决条款")
    return points[:6]
