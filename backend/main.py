from fastapi import FastAPI, HTTPException
app = FastAPI(title="Cloud FAQ Bot", version="1.0")
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from bot import ask_gemini

app = FastAPI(title="Cloud FAQ Bot", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    role: str
    content: str

class QuestionRequest(BaseModel):
    question: str
    history: Optional[List[Message]] = []

class BotResponse(BaseModel):
    answer: str
    question: str

@app.post("/ask", response_model=BotResponse)
def ask_question(request: QuestionRequest):
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    history = [
        {"role": msg.role, "parts": [msg.content]}
        for msg in request.history
    ]
    answer = ask_gemini(request.question, history)
    return BotResponse(answer=answer, question=request.question)

@app.get("/quick-ask")
def quick_ask(q: str):
    if not q:
        raise HTTPException(status_code=400, detail="Add your question like: ?q=What is AWS?")
    answer = ask_gemini(q)
    return {"question": q, "answer": answer}

@app.get("/health")
def health():
    return {"status": "ok", "bot": "Cloud FAQ Bot - Gemini"}

@app.get("/suggestions")
def suggestions():
    return {
        "suggestions": [
            "What is AWS EC2 and when should I use it?",
            "Difference between AWS S3 and GCP Cloud Storage?",
            "How does Azure pricing work?",
            "What is serverless computing?",
            "When should I use a database vs object storage?",
            "What is Kubernetes and do I need it?",
            "How do I reduce my AWS bill?",
            "What is the difference between AWS and GCP?"
        ]
    }