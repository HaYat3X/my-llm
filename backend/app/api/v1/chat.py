from fastapi import APIRouter
from schemas.chat import ChatRequest, ChatResponse
from domain.chat.service  import chat_with_ai

router = APIRouter()

'''
チャットエンドポイント
- クライアントからのメッセージと会話履歴を受け取り、AIからの返信を返す
- ChatRequest: クライアントからのリクエストモデル
- ChatResponse: AIからの返信モデル
'''
@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    reply = chat_with_ai(req.message, req.history)
    return ChatResponse(reply=reply)