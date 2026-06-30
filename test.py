import requests

url = "http://localhost:11434/api/chat"

payload = {
    "model": "gemma3:1b",
    "messages": [
        {
            "role": "user",
            "content": "What is AI?"
        }
    ],
    "stream": False
}

response = requests.post(url, json=payload)

print(response.json()["message"]["content"])