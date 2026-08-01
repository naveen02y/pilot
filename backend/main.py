from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)
import os

print("OPENAI_API_KEY =", os.getenv("OPENAI_API_KEY"))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routers import chat, autofill

app = FastAPI(title="CareerOps Copilot Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router)
app.include_router(autofill.router)

@app.get("/")
def read_root():
    return {
        "status": "ok",
        "message": "CareerOps Copilot Backend is running with LangChain & RAG!"
    }