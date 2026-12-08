# Architecture

```text
Browser: Thymeleaf + Bootstrap
  └─ Spring Boot (MVC pages + REST APIs)
       ├─ RainwaterCalculationService (deterministic calculation source of truth)
       ├─ SolutionComparisonService (transparent constraints; no invented local prices)
       ├─ Spring Data JPA → H2 by default / MySQL by environment configuration
       └─ AI proxy → FastAPI
            ├─ Pandas + NumPy rainfall CSV analysis
            ├─ OpenRouter provider adapter (OPENROUTER_API_KEY; model configurable)
            ├─ PDF extraction → chunking → local ONNX embeddings → ChromaDB
            └─ one OpenRouter tool-calling agent → allow-listed application tools
```

Spring Boot retains the original `com.hydrorain.guard` package and MVC pages. It owns saved assessment records, validation, deterministic calculations and the comparison response. The Python service owns AI model interaction, PDF retrieval and uploaded CSV analysis. The AI agent can only call declared Python functions; those functions read or call fixed Spring API routes. There is no arbitrary SQL, shell or URL tool.

OpenRouter handles hosted text generation and tool selection. Chroma's default ONNX embedding function runs locally; its model files may download the first time the knowledge base is used. A new collection name keeps local vectors separate from any older Gemini-vector collection. Local default: H2 file database under `data/`. Set `DATABASE_URL`, `DATABASE_USERNAME` and `DATABASE_PASSWORD` to use MySQL. `AI_SERVICE_URL` configures the Java-to-Python base URL. The browser rainfall and document pages call the local Python service on port 8000.
