from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Document Analyzer", version="0.1.0")

class SummarizeRequest(BaseModel):
    text: str = Field(...,min_length=1,max_length=20000)

class SummarizeResponse(BaseModel):
    summary: str


@app.get("/health")
def health():
    return {"status":"running"}

@app.post("/summarize",response_model=SummarizeResponse)
def summarize(payload:SummarizeRequest):
    text = (payload.text or "").strip()
    if not text:
        raise HTTPException(status_code=400,detail="text cannot be empty")

    #Fake summary first 20 words (we'll replace with LLM later)
    words = text.split()
    summary = " ".join(words[:20]) + ("..." if len(words) > 20 else "")
        

    return SummarizeResponse(summary=summary)

