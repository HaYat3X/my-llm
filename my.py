import requests
import json
import uuid
import datetime

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "minimax-m2.7:cloud"
# MODEL = "kimi-k2-thinking:cloud"


def chat(messages):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": messages,
            "stream": False
        }
    )
    return response.json()["message"]["content"]


def evaluate(case, user_response):
    messages = [
        {
            "role": "system",
            "content": """あなたは対人コミュニケーションのコーチです。

以下を評価してください：
- ロジック
- 安心感
- 信頼構築

JSON形式で厳密に出力してください。
余計な文章は禁止です。"""
        },
        {
            "role": "user",
            "content": f"""
ケース：
{case}

ユーザーの回答：
{user_response}

出力形式：
{{
  "logic": 数値,
  "empathy": 数値,
  "trust": 数値,
  "good": "...",
  "bad": "...",
  "improve": "..."
}}
"""
        }
    ]

    return chat(messages)


def summarize(full_conversation):
    messages = [
        {
            "role": "system",
            "content": """以下の対話を要約し、再利用可能な知見として整理してください。

JSON形式で出力：

{
  "situation": "...",
  "problem": "...",
  "insight": "...",
  "actionable": "...",
  "tags": ["..."]
}
"""
        },
        {
            "role": "user",
            "content": full_conversation
        }
    ]

    return chat(messages)


def save_log(data):
    with open("logs.json", "a") as f:
        f.write(json.dumps(data, ensure_ascii=False) + "\n")


def main():
    case = input("ケース: ")
    user_response = input("あなたの回答: ")

    # 評価
    eval_result = evaluate(case, user_response)
    print("\n=== 評価 ===")
    print(eval_result)

    conversation_log = f"""
ケース: {case}
ユーザー回答: {user_response}
評価: {eval_result}
"""

    # 深掘りループ
    messages = [
        {"role": "system", "content": "あなたは対人コミュニケーションのコーチです。深掘り質問に答えてください。"},
        {"role": "user", "content": conversation_log}
    ]

    while True:
        user_q = input("\n深掘り質問 (exitで終了): ")

        if user_q.lower() == "exit":
            break

        messages.append({"role": "user", "content": user_q})
        res = chat(messages)
        print("\nAI:", res)

        messages.append({"role": "assistant", "content": res})
        conversation_log += f"\nQ: {user_q}\nA: {res}"

    # 要約
    summary = summarize(conversation_log)
    print("\n=== 要約 ===")
    print(summary)

    # 保存
    log = {
        "id": str(uuid.uuid4()),
        "timestamp": datetime.datetime.now().isoformat(),
        "case": case,
        "conversation": conversation_log,
        "summary": summary
    }

    save_log(log)
    print("\n保存完了")


if __name__ == "__main__":
    main()