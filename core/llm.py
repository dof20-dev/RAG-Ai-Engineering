from ollama import Client

CHAT_MODEL = "qwen3:8b"
EMBED_MODEL = "bge-m3"

OLLAMA_HOST = "http://127.0.0.1:11434"

client = Client(host=OLLAMA_HOST)


def embed(text: str) -> list[float]:
    return client.embeddings(model=EMBED_MODEL, prompt=text)["embedding"]


def chat(prompt: str) -> str:
    response = client.chat(
        model=CHAT_MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"]