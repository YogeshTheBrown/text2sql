import ollama
import os

os.environ["OLLAMA_HOST"] = "http://10.20.13.216:11434"

resp = ollama.chat(
    model="qwen3:8b",
    messages=[{"role": "user", "content": "hello"}]
)

print(resp)
