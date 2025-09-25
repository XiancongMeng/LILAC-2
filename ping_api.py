# ping_api.py
import requests, json, pathlib

# 读取 openai_key.txt 的前两行：第1行是 base，第2行是 key
base, key = pathlib.Path("openai_key.txt").read_text(encoding="utf-8").splitlines()[:2]
url = f"{base.rstrip('/')}/chat/completions"

headers = {
    "Authorization": f"Bearer {key}",   # 注意：这里是字符串，不是变量名
    "Content-Type": "application/json"
}

payload = {
    "model": "deepseek-ai/DeepSeek-R1-0528-Qwen3-8B",  # 你的模型名
    "messages": [{"role": "user", "content": "用一句中文介绍你自己"}],
    "max_tokens": 128,
    "temperature": 0.7,
}

resp = requests.post(url, headers=headers, json=payload, timeout=60)
resp.raise_for_status()
print(resp.json()["choices"][0]["message"]["content"])
