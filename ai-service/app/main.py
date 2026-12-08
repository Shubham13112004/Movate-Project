from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.schemas.requests import ChatRequest, RagRequest
from app.llm.openrouter_provider import provider
from app.services.rainfall import analyze_csv
from app.rag.knowledge import ingest_pdf, answer as rag_answer
from app.tools import application_tools as toolset
from app.prompts.system_prompts import CHAT_SYSTEM, AGENT_SYSTEM
import json

app = FastAPI(title="Hydro Rain Guard AI Service", version="1.0.0", description="Rainfall analysis, OpenRouter integration, controlled tools and document-grounded answers.")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:8080","http://127.0.0.1:8080"], allow_methods=["GET","POST"], allow_headers=["*"])

@app.get("/health")
def health():
    return {"service":"hydro-rain-guard-ai","status":"ok","configured":provider.configured(),
        "provider":provider.name,
        "ai_status":"key detected" if provider.configured() else "AI provider not configured",
        "model":provider.model if provider.configured() else None}

@app.post("/api/rainfall/analyze")
async def rainfall_analyze(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(400,"Upload a .csv file.")
    data=await file.read(settings.max_upload_mb*1024*1024+1)
    if len(data)>settings.max_upload_mb*1024*1024:
        raise HTTPException(413,f"CSV exceeds {settings.max_upload_mb} MB upload limit.")
    try:
        result=analyze_csv(data)
        toolset.latest_rainfall_analysis={"filename":file.filename,"summary":result}
        return result
    except ValueError as exc: raise HTTPException(422,str(exc))

@app.get("/api/rainfall/latest")
def rainfall_latest():
    if toolset.latest_rainfall_analysis is None:
        return {"available":False,"message":"No rainfall CSV uploaded in this service session."}
    return {"available":True,"scope":"Latest uploaded historical CSV; not automatically matched to an assessment location or year.",**toolset.latest_rainfall_analysis}

@app.post("/api/chat")
def chat(request: ChatRequest):
    if not provider.configured():
        raise HTTPException(503,"AI provider not configured: set OPENROUTER_API_KEY in ai-service/.env.")
    context="No assessment was selected. Do not claim assessment-specific values."
    if request.assessment_id:
        try:
            import requests
            response=requests.get(f"{settings.spring_api}/assessments/{request.assessment_id}",timeout=settings.request_timeout)
            response.raise_for_status(); a=response.json()
            context=(f"Actual saved assessment from Spring Boot: id={a['id']}, name={a['assessmentName']}, city={a['city']}, "
                f"roof area={a['roofArea']} m2, roof={a['roofType']}, annual rainfall input={a['annualRainfall']} mm, "
                f"runoff coefficient={a['runoffCoefficient']}, gross annual calculation={a['grossAnnualLitres']} L, "
                f"net estimate={a['netAnnualLitres']} L. These are estimates and assumptions, not measured yield.")
        except Exception as exc: raise HTTPException(404,"Could not retrieve that assessment from Spring Boot.") from exc
    try:
        text=provider.generate(f"User question: {request.question}\n\nVerified application context:\n{context}", CHAT_SYSTEM)
        return {"answer":text,"assessment_id":request.assessment_id,"provider":provider.name,"model":provider.model}
    except Exception as exc: raise HTTPException(502,f"AI provider request failed: {exc}") from exc

@app.post("/api/documents/ingest")
async def document_ingest(file: UploadFile = File(...)):
    data=await file.read(settings.max_upload_mb*1024*1024+1)
    if len(data)>settings.max_upload_mb*1024*1024: raise HTTPException(413,"PDF upload is too large.")
    try: return ingest_pdf(file.filename or "reference.pdf",data)
    except RuntimeError as exc: raise HTTPException(503,str(exc))
    except ValueError as exc: raise HTTPException(422,str(exc))
    except Exception as exc: raise HTTPException(502,f"Document indexing failed: {exc}")

@app.post("/api/rag/ask")
def rag_ask(request: RagRequest):
    try: return rag_answer(request.question)
    except RuntimeError as exc: raise HTTPException(503,str(exc))
    except Exception as exc: raise HTTPException(502,f"Knowledge search failed: {exc}")

@app.post("/api/agent")
def agent(request: ChatRequest):
    if not provider.configured(): raise HTTPException(503,"AI provider not configured: set OPENROUTER_API_KEY in ai-service/.env.")
    prompt=f"User request: {request.question}\nSelected assessment id: {request.assessment_id or 'not provided'}. Only call a tool if required parameters are known; ask the user for missing ids. Explain using tool outputs only for factual application data. Do not fabricate values, prices or regulations."
    if request.assessment_id:
        prompt += f" You may use assessment_id={request.assessment_id} for a relevant assessment tool."
    try:
        messages=[{"role":"system","content":AGENT_SYSTEM},{"role":"user","content":prompt}]
        used_tools=[]
        response=None
        for _ in range(4):
            response=provider.complete_with_tools(messages,toolset.TOOL_DECLARATIONS)
            messages.append(response)
            calls=response.get("tool_calls") or []
            if not calls:
                break
            for call in calls:
                function_call=call.get("function") or {}
                name=function_call.get("name","")
                function=toolset.TOOL_FUNCTIONS.get(name)
                if function is None:
                    result={"error":"Tool is not allow-listed."}
                else:
                    try:
                        raw_args=function_call.get("arguments") or {}
                        args=json.loads(raw_args) if isinstance(raw_args,str) else raw_args
                        if not isinstance(args,dict): raise ValueError("Tool parameters must be an object.")
                        result=function(**args)
                        used_tools.append(name)
                    except Exception as exc:
                        result={"error":str(exc)}
                messages.append({"role":"tool","tool_call_id":call.get("id"),
                    "content":json.dumps(result,ensure_ascii=False,default=str)})
        answer=response.get("content") if response else None
        return {"answer":answer or "The agent could not produce a text explanation from the available evidence.","tool_calls":used_tools,"tool_calling":"OpenRouter Chat Completions; server executes allow-listed functions"}
    except Exception as exc: raise HTTPException(502,f"AI agent request failed: {exc}") from exc
