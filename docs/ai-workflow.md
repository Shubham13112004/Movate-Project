# AI workflow and safeguards

## Chat

Spring proxies the chat request to FastAPI. If an assessment ID is supplied, Python fetches the saved assessment from Spring Boot and includes its actual stored calculation values in the model context. The system instruction distinguishes estimates from measured supply and forbids unsupported prices, laws, engineering conclusions or assessment values. OpenRouter calls use its Chat Completions API. Without `OPENROUTER_API_KEY`, the service returns an explicit 503 and does not produce placeholder answers.

## Retrieval-augmented generation

An operator uploads a PDF. The service extracts text per page, skips empty pages, splits text into chunks while retaining filename/page metadata, creates local ONNX embeddings through Chroma's default embedding function, and upserts chunks into persistent local ChromaDB. A query embeds the question locally, retrieves nearest chunks and applies a similarity-distance threshold. OpenRouter answers only from retrieved excerpts and cites document/page. If no evidence passes retrieval, the answer says the indexed knowledge base is insufficient. The index begins empty; ingestion reports success only after chunks are stored. The embedding model may download on first use. A new collection name avoids mixing local vectors with older Gemini vectors.

## Controlled agent

OpenRouter receives five named functions: `get_assessment`, `calculate_rainwater_potential`, `compare_harvesting_solutions`, `get_rainfall_analysis`, and `search_water_documents`. Python executes functions locally and sends results back as tool messages. Assessment tools call fixed Spring endpoints; rainfall returns only the last CSV analysis in the active Python process; document search accesses only ChromaDB. The tool allow-list does not include SQL, shell, arbitrary URLs or general network access. The model explains returned evidence; Java remains the calculation source of truth.

## Failure paths

- Missing key: AI chat, agent and grounded answer generation report not configured; local embeddings, retrieval, deterministic application features and Pandas analysis continue.
- Missing Spring service: assessment tools fail with an upstream error; no fabricated assessment is returned.
- Empty knowledge base or insufficient retrieval: explicit insufficient-evidence response.
- Invalid CSV: schema/type/negative-value issues are itemized and invalid rows are excluded with counts.
- OpenRouter timeout/provider error: surfaced as an API error rather than a canned AI response.
