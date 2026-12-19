import pickle
from pathlib import Path

import numpy as np

from core.llm import embed

DOCS_DIR = Path("docs")
CACHE = Path("index_cache.pkl")


def load_chunks() -> list[dict]:
    chunks = []
    for path in sorted(DOCS_DIR.rglob("*")):
        if path.suffix.lower() not in {".md", ".txt"}:
            continue
        text = path.read_text(encoding="utf-8")
        for i, part in enumerate(text.split("\n\n")):
            part = part.strip()
            if part:
                chunks.append({"source": f"{path.name}#{i}", "text": part})
    return chunks


def build_index(chunks):
    if CACHE.exists():
        with CACHE.open("rb") as f:
            return pickle.load(f)

    vectors = np.array([embed(c["text"]) for c in chunks], dtype=np.float32)
    vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)

    with CACHE.open("wb") as f:
        pickle.dump(vectors, f)
    return vectors