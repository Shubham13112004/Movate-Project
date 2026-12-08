# Hydro Rain Guard — Applied AI interview demo

A runnable interview demonstration that keeps rainwater calculations deterministic in Java and uses a separate Python service for uploaded rainfall analysis, OpenRouter answers, local-embedding PDF RAG, and one controlled tool-calling assistant.

## What is included

- Spring Boot + Thymeleaf assessment flow with validation, saved history, calculation results, solution comparison and downloadable HTML report.
- H2 local database by default. MySQL is supported by the included Connector/J driver; the supplied starter had no database layer or configured schema.
- FastAPI CSV rainfall analysis using Pandas and NumPy. Uploads are treated as historical records, not forecasts.
- OpenRouter Chat Completions provider adapter with a clear no-key response. No fake AI response is returned.
- PDF text extraction, chunking, local Chroma ONNX embeddings and ChromaDB retrieval; the index starts empty.
- One allow-listed agent that can retrieve assessments/calculations/solution comparisons from Spring Boot, inspect the latest rainfall upload, and search indexed references.
- Architecture, feature, calculation, AI workflow and interview preparation notes under `docs/`.

## Requirements

- Java 21 or newer and Maven 3.9+.
- Python 3.11 or newer.
- Internet access for initial Maven/pip dependency downloads, the first local embedding-model download and OpenRouter API calls.
- An OpenRouter API key is needed for live generation. Without it, assessment, history, report, rainfall analysis and local PDF indexing remain available; generation returns a configuration message.

## Run the Spring Boot application

From the project root in PowerShell:

```powershell
mvn spring-boot:run
```

Open `http://localhost:8080`. H2 persists to `./data/hydro-rain-guard` and its console is at `http://localhost:8080/h2-console` (JDBC URL `jdbc:h2:file:./data/hydro-rain-guard;AUTO_SERVER=TRUE`, user `sa`, blank password).

The interview ZIP also includes a prebuilt Java artifact at `run/hydro-rain-guard.jar`; with Java 21+, run `java -jar run/hydro-rain-guard.jar` from the extracted project root if Maven is not installed.

To use MySQL, copy `application-local.properties.example` to `application.properties`, set the local password (or set `DATABASE_PASSWORD` in the process environment), then run from the project root. The JDBC URL creates `hydro_rain_guard` if it does not exist. The local `application.properties` is ignored by Git and excluded from the ZIP.

Alternatively, set these connection environment variables in PowerShell before running Maven:

```powershell
$env:DATABASE_URL = "jdbc:mysql://localhost:3306/hydro_rain_guard"
$env:DATABASE_USERNAME = "your_local_user"
$env:DATABASE_PASSWORD = "your_local_password"
mvn spring-boot:run
```

Do not put real credentials in source control or the project ZIP.

## Run the Python service

In a second PowerShell window:

```powershell
cd ai-service
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload --port 8000
```

The API is at `http://localhost:8000`; interactive API documentation is at `/docs`. For live AI, set `OPENROUTER_API_KEY` in the environment before starting Uvicorn, or add it to the local `ai-service/.env` file. `.env` is ignored by Git. Never commit it. `OPENROUTER_MODEL` defaults to `openrouter/free` and can be changed there. Free model availability and rate limits are provider-controlled.

For WSL, use an Ubuntu terminal:

```bash
cd /mnt/d/Projects/hydro-rain-guard-starter/hydro-rain-guard/ai-service
source ~/venvs/hydro-ai/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Add `OPENROUTER_API_KEY=your-key` to the ignored local `ai-service/.env` file before starting Uvicorn. Do not overwrite an existing `.env`; add or update the variable in it. In WSL, the service attempts to discover the Windows host gateway for calls to Spring Boot; set `SPRING_API_BASE_URL` explicitly if your WSL network setup uses a different route.

## Demonstration path

1. Create an assessment with the form. Save the returned assessment ID shown in the result/history URL context.
2. Explain gross potential vs net estimate and the first-flush assumption.
3. Show history and open/download the report.
4. Upload a CSV with `date,rainfall_mm` columns. Use your own records; the app supplies no fabricated rainfall data.
5. Open the assistant. Without a key, show the honest configuration response. With a key, ask about a saved assessment and then demonstrate the agent tool button.
6. With a key, upload a legitimate text-based rainwater PDF to the knowledge base and ask a question whose answer is in that source; point out the returned document/page.

## Scope notes

- Solution structure capacities and costs are not invented. Tank capacity requires demand/storage duration; recharge sizing requires design dimensions and infiltration assessment. Cost remains “not estimated” until supported by sourced local rates.
- RAG uses local Chroma ONNX embeddings and starts with an empty local collection; the embedding model may download on first use. Scanned PDFs require OCR and are reported as non-extractable. OpenRouter is only required to generate answers from retrieved evidence.
- Rainfall analysis stores the latest upload in Python process memory for agent access; restarting Python clears that session summary. CSV analysis itself is available without an OpenRouter key.
- The H2 console is intended for local demonstration use.
- No deployment is included. No JUnit/test suite has been added.

See `docs/` for architecture, formulas, feature details and the interview guide.
