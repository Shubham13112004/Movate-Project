# Movate AI Engineer interview guide

## What the supplied role description asks for

This is a trainee AI Engineer role supporting AI/GenAI solutions across business and engineering functions. The description specifically emphasizes:

- Python and OOP; Pandas/NumPy for data preparation and analysis.
- Prompt engineering and practical LLM interaction patterns.
- API-based model integration and AI solution workflows.
- Basic agent concepts, tool integration and task orchestration.
- Data integration, databases and data pipelines.
- Clean, reusable code; debugging and improvement before deployment.
- Documentation, experimentation, collaboration, communication, analytical problem solving and learning.

The process listed is aptitude + technical assessment, technical L1, technical L2, managerial and HR. Exact questions are not guaranteed by the description.

## A concise project introduction

“Hydro Rain Guard is a two-service applied AI demo. Spring Boot owns validated assessments, persisted history and deterministic rainwater calculations; Java is the source of truth for numbers. A FastAPI service handles uploaded CSV analysis with Pandas/NumPy, OpenRouter generation and tool calling, and local ONNX embeddings for PDF RAG. With a key, the assistant uses actual Spring assessment context, one allow-listed agent can retrieve application data, and RAG answers cite indexed source pages. Without a key, core planning and PDF indexing still work while generation reports that it is unconfigured. I made assumptions visible and avoided inventing construction prices or rainfall data.”

## Technical topics worth discussing

- **Pandas/NumPy:** schema normalization, date/numeric parsing, invalid-row accounting, grouping by month/year and summary statistics.
- **Prompt design:** clear role, trusted context, task-specific constraints, missing-evidence behavior and citations; validate behavior rather than assuming a prompt guarantees truth.
- **LLM integration:** provider boundary, environment-based key, timeouts, structured request/response DTOs, rate/error handling and a no-key path.
- **RAG:** PDF extraction → chunks with page metadata → embeddings → ChromaDB → similarity retrieval → grounded generation with citations; explain retrieval can still miss evidence.
- **Agent:** model selects from a narrow tool schema; server validates and executes fixed functions; model receives actual results; no unrestricted SQL or shell.
- **Data and APIs:** Java/MySQL or H2 persistence, REST DTOs, service boundaries, source-of-truth ownership, file validation and error responses.
- **Evaluation/debugging:** explain representative input cases, expected formula outputs, malformed CSVs, missing key, missing assessment ID, empty index and upstream timeout. Do not claim you ran checks that you did not run.
- **AI productivity tools:** describe how you use a copilot to accelerate iteration while reviewing generated code, checking sources and retaining ownership of design decisions.

## Attitude signals

Be curious and specific. State assumptions before conclusions, separate measured data from estimates, admit what you do not know, and describe how you would verify it. Explain trade-offs in plain language, listen to the interviewer, collaborate through clarifying questions, and take feedback without becoming defensive. Show responsible delivery: protect keys, constrain tools, surface failures and document decisions.

## Five realistic questions with answer outlines

1. **How does your application decide what should use an LLM?**  
   Arithmetic and validation stay deterministic in Java. The model explains supplied results, interprets natural-language questions, selects from approved tools and summarizes retrieved references. This keeps numeric outputs reproducible and auditable.

2. **How does your rainfall pipeline handle dirty data?**  
   It validates required columns, parses dates and rainfall as typed values, flags missing/non-numeric/invalid dates and negative measurements, reports invalid row numbers/counts, excludes invalid rows transparently, then aggregates the remaining historical records by month/year and computes summary statistics. It never fills gaps with fabricated observations.

3. **Explain RAG and one limitation.**  
   Documents are extracted, split into page-tagged chunks, embedded and stored. A question retrieves semantically close chunks; the model answers from those excerpts and cites source pages. Retrieval can miss relevant context or return weak matches, so the service uses a threshold and says evidence is insufficient when nothing qualifies.

4. **How do you keep an agent safe and useful?**  
   I expose only five typed functions, validate IDs and call fixed backend endpoints. The model cannot issue SQL, shell commands or arbitrary API calls. I pass actual tool output back for explanation, and report missing inputs or upstream errors instead of making up answers.

5. **What happens when the OpenRouter API key is absent or the provider fails?**
   The key is read from environment configuration and never committed. Health reports AI configuration, AI endpoints return a clear configuration error when missing, and deterministic assessment/history/CSV functions remain available. Timeouts and provider errors are surfaced clearly; they do not trigger a fake fallback answer.

## Five-minute live demonstration

| Time | Demo |
|---|---|
| 0:00–0:30 | Explain Java owns assessment data and numeric calculations; Python adds AI/data workflows |
| 0:30–1:30 | Create an assessment; call out formula, coefficient and first-flush assumption |
| 1:30–2:00 | Compare options; explain why unsupported cost/capacity claims are withheld |
| 2:00–2:40 | Open history and download/print the report |
| 2:40–3:25 | Upload a prepared historical CSV; show invalid rows and monthly/yearly summaries |
| 3:25–4:15 | Show assistant status; with a key, ask about assessment and use agent tools; without one, demonstrate honest fallback |
| 4:15–5:00 | If key and source PDF are available, ingest and query it; finish with the evidence/citation and system boundaries |

**Preparation tip:** make one clean CSV and one legitimate, text-based PDF ready before an interview. Practice both no-key and configured-key paths. Keep the no-key path honest and ensure all Java/Python services are started before the interview.
