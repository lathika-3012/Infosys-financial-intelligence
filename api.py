from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag import ask_question

app = FastAPI(
    title="Infosys Financial Intelligence API",
    description="Financial report question-answering API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:5174",
    "http://127.0.0.1:5174"
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {
        "status": "online",
        "service": "Infosys Financial Intelligence API"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.post("/ask")
def ask(request: QuestionRequest):
    answer, documents = ask_question(request.question)

    sources = []

    for document in documents:
        source = document.metadata.get("source", "Unknown")

        if source not in sources:
            sources.append(source)

    return {
        "answer": answer,
        "sources": sources
    }