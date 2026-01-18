import uvicorn
from fastapi import FastAPI, HTTPException, Request, UploadFile, File
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from .nlu_engine import NLUEngine
from .dispatcher import Dispatcher
from .pii_protector import PIIProtector

app = FastAPI(title="AI Customer Support Agent API")
templates = Jinja2Templates(directory="templates")

# Initialize core components
nlu = NLUEngine()
dispatcher = Dispatcher()
privacy = PIIProtector()

class QueryRequest(BaseModel):
    user_id: str
    query: str

class QueryResponse(BaseModel):
    status: str
    response: str
    intent: str
    confidence: float
    escalated: bool
    redacted_query: str

class TextRequest(BaseModel):
    question: str
    answer: str

@app.post("/chat", response_model=QueryResponse)
async def chat(request: QueryRequest):
    try:
        # 1. Privacy Protection (PII Redaction)
        redacted_query = privacy.redact(request.query)
        
        # 2. Semantic FAQ Check (First line of defense)
        faq_answer = nlu.get_semantic_answer(redacted_query)
        if faq_answer:
            return QueryResponse(
                status="success",
                response=faq_answer,
                intent="faq_match",
                confidence=1.0,
                escalated=False,
                redacted_query=redacted_query
            )

        # 3. Intent Classification
        classification = nlu.classify_intent(redacted_query)
        intent = classification['intent']
        confidence = classification['confidence']

        # 4. Escalation Logic
        # If confidence is low, escalate to human
        if confidence < 0.55:
            return QueryResponse(
                status="escalated",
                response="I'm not 100% sure I understand. I've escalated this to a human agent who will join shortly.",
                intent=intent,
                confidence=confidence,
                escalated=True,
                redacted_query=redacted_query
            )

        # 5. Routing to Specialized Handlers
        handler_response = dispatcher.route(intent, redacted_query)

        return QueryResponse(
            status="success",
            response=handler_response,
            intent=intent,
            confidence=float(confidence),
            escalated=False,
            redacted_query=redacted_query
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/add_text")
async def add_text(request: TextRequest):
    try:
        nlu.add_qa(request.question, request.answer)
        return {"status": "success", "message": "Q&A pair added to knowledge base"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/upload_document")
async def upload_document(file: UploadFile = File(...)):
    try:
        content = await file.read()
        if len(content) > 5 * 1024 * 1024:  # 5MB limit
            raise HTTPException(status_code=413, detail="File too large. Maximum size is 5MB.")
        nlu.add_document(content, file.filename)
        return {"status": "success", "message": f"Document '{file.filename}' added to knowledge base"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health():
    return {"status": "operational"}

@app.get("/")
def chat_ui(request: Request):
    return templates.TemplateResponse("chat.html", {"request": request})

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
