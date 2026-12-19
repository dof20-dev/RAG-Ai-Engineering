from core.agents import persona_answer, tools_answer
from core.ui import show

_chunks = None


def _ensure_index():
    from core.index import build_index, load_chunks

    global _chunks
    if _chunks is None:
        _chunks = (load_chunks(),)
        _chunks = (_chunks[0], build_index(_chunks[0]))
    return _chunks


PERSONA_AGENTS = {
    "rag": True,
    "tutor": True,
    "interviewer": True,
    "writer": False,
    "mentor":True
}


def ask(question: str, agent: str = "rag") -> str:
    if agent in PERSONA_AGENTS:
        return persona_answer(question, agent, use_docs=PERSONA_AGENTS[agent])
    if agent == "tools":
        return tools_answer(question)
    available = ", ".join([*PERSONA_AGENTS, "tools"])
    return f"Неизвестный агент: {agent}. Доступны: {available}"


def run(question: str, agent: str = "rag") -> None:
    show(question, ask(question, agent), agent)