import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate(prompt, model="minimax-m2.7:cloud"):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        }
    )
    
    return response.json()["response"]


def main():
    case = input("ケース: ")
    user_response = input("あなたの返答: ")

    prompt = f"""
あなたは対人コミュニケーションのコーチです。

以下のユーザーの発言を評価してください。

評価軸：
- ロジック（0〜100）
- 安心感（0〜100）
- 信頼構築（0〜100）

出力形式（JSON）：
{{
  "logic": 数値,
  "empathy": 数値,
  "trust": 数値,
  "good": "...",
  "bad": "...",
  "improve": "..."
}}

ケース：
{case}

ユーザーの返答：
{user_response}
"""

    result = generate(prompt)

    print("\n=== 生レスポンス ===")
    print(result)

    try:
        parsed = json.loads(result)
        print("\n=== パース後 ===")
        print(json.dumps(parsed, indent=2, ensure_ascii=False))
    except:
        print("\n⚠ JSONパース失敗（後で改善）")


if __name__ == "__main__":
    main()