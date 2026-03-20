from fastapi import FastAPI
from api.v1.chat import router as chat_router

app = FastAPI(
    title="LLM Decision Support API",
    description="対人意思決定トレーニングAPI",
    version="0.1.0",
)

app.include_router(chat_router, prefix="/api/v1")