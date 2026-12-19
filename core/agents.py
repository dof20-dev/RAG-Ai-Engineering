from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent

from core.llm import OLLAMA_HOST
from core.index import build_index, load_chunks
from core.prompts import PROMPTS, SIGNATURE
from core.rag import retrieve

_chunks = load_chunks()
_index = build_index(_chunks)


def _context(question: str) -> str:
    found = retrieve(question, _chunks, _index)
    return "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in found)


def _sign(text: str) -> str:
    text = text.strip()
    if text.endswith(SIGNATURE):
        return text
    return f"{text}\n\n{SIGNATURE}"


def persona_answer(question: str, agent: str, use_docs: bool = True) -> str:
    llm = ChatOllama(model="qwen3:8b", temperature=0.2, base_url=OLLAMA_HOST)
    user = question
    if use_docs:
        user = f"Контекст:\n{_context(question)}\n\nВопрос: {question}"
    messages = [("system", PROMPTS[agent]), ("user", user)]
    return _sign(llm.invoke(messages).content)


@tool
def search_docs(query: str) -> str:
    """Ищет информацию в документах о человеке: опыт, стек, цели, проекты."""
    return _context(query)


@tool
def calculator(expression: str) -> str:
    """Считает арифметическое выражение, например 12 * (3 + 4)."""
    allowed = set("0123456789+-*/(). ")
    if not set(expression) <= allowed:
        return "Разрешены только цифры и знаки + - * / ( )"
    try:
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception as exc:
        return f"Ошибка: {exc}"


def tools_answer(question: str) -> str:
    llm = ChatOllama(model="qwen3:8b", temperature=0, base_url=OLLAMA_HOST)
    agent = create_react_agent(llm, [search_docs, calculator])
    result = agent.invoke({"messages": [("user", question)]})
    return _sign(result["messages"][-1].content)