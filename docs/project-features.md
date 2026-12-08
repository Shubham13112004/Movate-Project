# Project features

| Area | Behavior | Boundary / limitation |
|---|---|---|
| Assessment | Validates roof area, rainfall, roof/soil types and site fields; optional runoff override and daily demand | User inputs remain estimates; no location-based rainfall lookup |
| Calculation | Java computes gross volume, net after assumed first flush, daily average and demand-capped volume | No LLM calculation; one first-flush event is a declared assumption |
| Comparison | Storage tank, recharge pit and trench with pros/limitations and missing-input status | Costs are unestimated without sourced local rates. Recharge dimensions/infiltration are required to size structures |
| History / report | JPA records saved inputs and gross/net calculations; HTML attachment can be saved or printed to PDF | Report says when AI/rainfall attachments are absent |
| Rainfall CSV | `date`, `rainfall_mm`; reports validation, invalid rows, monthly/yearly totals, record average/min/max | Uploaded historical observations only, never a forecast. Latest analysis is process-memory state for agent tool |
| OpenRouter chat | Optional model explanation; can load a selected saved assessment from Spring Boot | Missing key returns 503 configuration message; provider errors are surfaced; free model availability and limits are provider-controlled |
| RAG | PDF extraction, page-level chunks, local Chroma ONNX embeddings, semantic retrieval, OpenRouter-grounded generation and source/page citations | Empty until an operator indexes a legitimate PDF; the embedding model may download on first use |
| Agent | OpenRouter may choose among five allow-listed functions, executed server-side | Assessment functions need a saved positive ID; no arbitrary access |

API overview:

- Spring: `GET/POST /api/assessments`, `GET /api/assessments/{id}`, `POST /api/assessments/compare`, downloadable `GET /api/assessments/{id}/report`, `GET /api/ai/status`, `POST /api/ai/chat`, `POST /api/ai/agent`.
- Python: `GET /health`, `POST /api/rainfall/analyze` (multipart CSV), `POST /api/chat`, `POST /api/documents/ingest` (multipart PDF), `POST /api/rag/ask`, `POST /api/agent`.
