from infra.ollama.client import chat
from infra.ollama.prompt import SYSTEM_PROMPT

'''
ユーザーの回答を評価する関数
- case: ケースの説明
- user_response: ユーザーの回答
- AIに評価してもらうためのプロンプトを作成し、chat関数を呼び出す
- AIからの評価結果を返す
'''
def chat_with_ai(message, history):
    messages = []

    # system
    messages.append({
        "role": "system",
        "content": SYSTEM_PROMPT
    })

    # 過去履歴
    for h in history:
        messages.append({
            "role": h.role,
            "content": h.content
        })

    # 今回入力
    messages.append({
        "role": "user",
        "content": message
    })

    # Ollama呼び出し
    reply = chat(messages)

    return reply