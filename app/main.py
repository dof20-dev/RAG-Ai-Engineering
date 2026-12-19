from fastapi import FastAPI
from pydantic import BaseModel

from core.agents import persona_answer, tools_answer

app = FastAPI(title="AI Engineer API")


class ChatRequest(BaseModel):
    question: str
    agent: str = "interviewer"
    mode: str = "persona"


class ChatResponse(BaseModel):
    answer: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    if req.mode == "tools":
        answer = tools_answer(req.question)
    else:
        answer = persona_answer(req.question, agent=req.agent)
    return ChatResponse(answer=answer)