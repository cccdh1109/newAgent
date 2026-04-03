# LangChain + FastAPI 多 Agent 营销与合同分析系统

这是一个可直接部署的、可扩展的智能业务中台示例，支持：

- **合同分析 Agent**
  - 自动识别合同内容
  - 合同分类（销售合同、采购合同、租赁合同、贷款合同）
  - 合同主要信息提炼（签约方、付款方式等）
  - 自动生成付款计划
- **营销 Agent**
  - 对话式营销文案/海报内容快速生成
  - 企微社群客户咨询合规自动应答
  - 标准化营销活动方案生成
- **RAG 知识库**（基于本地文档与向量检索）
- **Tool 调用机制**（合同/营销工具 + 外部 API 工具）
- **FastAPI 接口化服务**，便于对接前端或企业系统

## 架构

```text
app/
  api/                # FastAPI 路由
  core/               # 配置、模型、依赖注入
  agents/             # 多 Agent 协作逻辑
  tools/              # 可被 Agent 调用的工具
  rag/                # 知识库索引与检索
  schemas/            # Pydantic 数据结构
  services/           # 编排服务层
  main.py             # FastAPI 入口
knowledge_base/       # RAG 文档目录
```

## 快速启动

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

访问：
- `GET /health`
- `POST /api/v1/contracts/analyze`
- `POST /api/v1/marketing/chat`
- `POST /api/v1/knowledge/reindex`

## 环境变量

- `OPENAI_API_KEY`：如使用 OpenAI 模型请配置
- `OPENAI_MODEL`：默认 `gpt-4o-mini`
- `ENABLE_EXTERNAL_API`：是否开启外部 API 调用（默认 false）
- `EXTERNAL_API_BASE_URL`：外部 API 地址（可选）

## Docker 部署

```bash
docker build -t multi-agent-biz .
docker run -p 8000:8000 --env-file .env multi-agent-biz
```

## 示例请求

### 合同分析

```bash
curl -X POST http://localhost:8000/api/v1/contracts/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "contract_text": "甲方：A公司。乙方：B公司。本合同为销售合同，货款总额120000元，分三期付款...",
    "start_date": "2026-05-01"
  }'
```

### 营销对话

```bash
curl -X POST http://localhost:8000/api/v1/marketing/chat \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "demo-001",
    "user_message": "帮我做一个母亲节鲜花套餐活动，输出企微群可发文案和海报要点"
  }'
```
