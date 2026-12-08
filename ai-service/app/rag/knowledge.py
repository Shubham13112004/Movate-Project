from pathlib import Path
import hashlib
from pypdf import PdfReader
import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from app.config import settings

def collection():
    client = chromadb.PersistentClient(path=settings.chroma_path)
    # Keep this collection separate from any older Gemini-vector index because
    # embedding dimensions differ. Chroma's default ONNX model runs locally.
    embedding = DefaultEmbeddingFunction()
    return client.get_or_create_collection("water_reference_documents_local", embedding_function=embedding, metadata={"hnsw:space":"cosine"})

def ingest_pdf(filename: str, data: bytes) -> dict:
    if not filename.lower().endswith(".pdf"):
        raise ValueError("Only PDF files are supported.")
    import tempfile
    with tempfile.NamedTemporaryFile(suffix=".pdf") as temp:
        temp.write(data); temp.flush()
        reader = PdfReader(temp.name)
        chunks, metadata, ids = [], [], []
        digest = hashlib.sha256(data).hexdigest()[:16]
        for page_number, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()
            if not text:
                continue
            for offset in range(0, len(text), 1000):
                chunk = text[offset:offset + 1200].strip()
                if chunk:
                    chunks.append(chunk); metadata.append({"source":Path(filename).name,"page":page_number}); ids.append(f"{digest}-{page_number}-{offset}")
    if not chunks:
        raise ValueError("No extractable text found. Scanned/image-only PDFs need OCR before ingestion.")
    col = collection()
    col.upsert(ids=ids, documents=chunks, metadatas=metadata)
    return {"indexed": True, "document": Path(filename).name, "pages_with_text": len(set(m["page"] for m in metadata)), "chunks_indexed": len(chunks)}

def retrieve(question: str) -> list[dict]:
    col = collection()
    if col.count() == 0:
        return []
    found = col.query(query_texts=[question], n_results=min(4, col.count()), include=["documents","metadatas","distances"])
    results=[]
    for doc, meta, distance in zip(found["documents"][0], found["metadatas"][0], found["distances"][0]):
        if distance <= 0.65:
            results.append({"text":doc,"source":meta.get("source"),"page":meta.get("page"),"distance":round(float(distance),4)})
    return results

def answer(question: str) -> dict:
    sources = retrieve(question)
    if not sources:
        return {"answer":"The knowledge base does not contain sufficient indexed evidence to answer that question.","sources":[],"evidence_found":False}
    from app.llm.openrouter_provider import provider
    from app.prompts.system_prompts import RAG_SYSTEM
    context = "\n\n".join(f"[Source: {s['source']}, page {s['page']}] {s['text']}" for s in sources)
    text = provider.generate(f"Question: {question}\n\nRetrieved excerpts:\n{context}", RAG_SYSTEM)
    return {"answer":text,"sources":[{"document":s["source"],"page":s["page"]} for s in sources],"evidence_found":True}
