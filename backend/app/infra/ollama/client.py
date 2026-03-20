import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "minimax-m2.7:cloud"
# MODEL = "kimi-k2-thinking:cloud"

'''
Ollama APIを呼び出してチャットする関数
- messages: Ollama APIに渡すメッセージのリスト
- model: 使用するモデル（デフォルトはMODEL定数）
- APIからの返信を返す'''
def chat(messages, model=MODEL):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": model,
            "messages": messages,
            "stream": False
        }
    )

    return response.json()["message"]["content"]