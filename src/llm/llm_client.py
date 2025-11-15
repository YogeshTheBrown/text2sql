import ollama
import os

class LLMClient:
    """
    Wrapper for calling local chatOllama models
    """
    def __init__(self, model = "qwen3:8b"):
        self.model = model
        os.environ["OLLAMA_HOST"] = "http://10.20.13.216:11434"
    
    def complete(self, system_prompt, user_prompt, temperature = 0.0):
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        response = ollama.chat(
            model = self.model,
            messages = messages,
            options = {"temperature": temperature}
        )

        return response["message"]["content"]