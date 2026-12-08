# Hydro Rain Guard AI service

FastAPI service for uploaded rainfall CSV analysis, OpenRouter generation and function calling, plus local-embedding PDF-to-Chroma retrieval.

## Start

From this directory, use Python 3.11+:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload --port 8000
```

Set `OPENROUTER_API_KEY` in the ignored local `.env` file to enable hosted generation. `OPENROUTER_MODEL` defaults to `openrouter/free`; free-model availability and rate limits are provider-controlled. OpenRouter uses its OpenAI-compatible Chat Completions endpoint. The server executes only its declared application tools. With no key, `/health` reports that generation is not configured; chat, agent and grounded answer generation return a clear service error. CSV analysis and local document embedding/indexing remain usable.

For WSL, create the virtual environment under your Linux home folder, activate it each time, then run this service from the mounted project folder:

```bash
cd /mnt/d/Projects/hydro-rain-guard-starter/hydro-rain-guard/ai-service
source ~/venvs/hydro-ai/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Chroma's default ONNX embedding function runs locally and may download its model on first use. The service uses a separate collection for these local vectors so they are not mixed with any old Gemini-embedding collection. In WSL, the service attempts to discover the Windows host gateway for calls to Spring Boot; set `SPRING_API_BASE_URL` explicitly in `.env` if your WSL network setup uses a different route.

Keep `.env` private and never commit or paste API keys into source files or chat.

## Endpoints

- `GET /health`
- `POST /api/rainfall/analyze` — multipart CSV with `date,rainfall_mm`; no forecasts are created.
- `GET /api/rainfall/latest` — most recent upload summary in process memory.
- `POST /api/chat` — question plus optional saved assessment ID.
- `POST /api/documents/ingest` — multipart text-based PDF, chunked by page and indexed in local ChromaDB.
- `POST /api/rag/ask` — semantic retrieval and cited answer.
- `POST /api/agent` — OpenRouter chooses only from the server allow-list of five functions.

Swagger UI: `http://localhost:8000/docs`.

The local vector collection starts empty. PDF contents and embeddings are stored locally under `CHROMA_PATH`. The latest rainfall analysis is session memory and resets when the service restarts.
