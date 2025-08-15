import requests
import json

url = "http://localhost:11434/api/chat"
headers = {"Content-Type": "application/json"}

payload = {
    "model": "llama3",
    "messages": [
        {"role": "user", "content": "Write me a short poem about the moon."}
    ],
    "stream": True
}
with requests.post(url, headers=headers, json=payload, stream=True) as r:
    for line in r.iter_lines():
        if line:
            data = json.loads(line)
            print(data)
            if "message" in data and "content" in data["message"]:
                print(data["message"]["content"], end="", flush=True)
