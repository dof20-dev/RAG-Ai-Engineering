import numpy as np

from core.llm import chat, embed


def retrieve(query: str, chunks: list[dict], index: np.ndarray, k: int = 3) -> list[dict]:
    q = np.array(embed(query), dtype=np.float32)
    q = q / np.linalg.norm(q)
    scores = index @ q
    top = np.argsort(scores)[::-1][:k]
    return [{**chunks[i], "score": float(scores[i])} for i in top]


def rag_answer(query: str, chunks: list[dict], index: np.ndarray) -> str:
    found = retrieve(query, chunks, index)
    context = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in found)
    prompt = (
        "Ответь на вопрос, используя только контекст ниже. "
        "Если ответа в контексте нет, так и скажи.\n\n"
        f"Контекст:\n{context}\n\nВопрос: {query}"
    )
    answer = chat(prompt)

    sources = []
    for c in found:
        if c["source"] not in sources:
            sources.append(c["source"])

    return answer + "\n\nИсточники: " + ", ".join(sources)