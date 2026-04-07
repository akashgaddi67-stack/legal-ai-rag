import requests

API_KEY = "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"

def call_api(prompt):
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "mistralai/mixtral-8x7b-instruct",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
    )

    return response.json()["choices"][0]["message"]["content"]


def risk_agent(text):
    prompt = f"""
You are a legal risk analyzer.

ONLY use the given context.
DO NOT assume anything.

If no risks found, say: "No risks found in document."

Context:
{text}

Output:
"""
    return call_api(prompt)