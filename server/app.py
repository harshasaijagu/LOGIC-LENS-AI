from typing import Dict, List

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agents.flowchart_agent import FlowchartAgent
from agents.summary_agent import SummaryAgent
from agents.tutor_chat_agent import TutorChatAgent
from core.config import DEFAULT_ALLOWED_ORIGINS, DEFAULT_MODEL_NAME
from core.mermaid_utils import normalize_mermaid
from llm.openai_client import OpenAILLM

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=DEFAULT_ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CodeRequest(BaseModel):
    code: str


class ChatRequest(BaseModel):
    code: str
    summary: str
    mermaid: str
    messages: List[Dict[str, str]]


llm = OpenAILLM(DEFAULT_MODEL_NAME)
summary_agent = SummaryAgent(llm)
flowchart_agent = FlowchartAgent(llm)


@app.post("/flow")
async def get_mermaid(request: CodeRequest) -> Dict[str, str]:
    try:
        summary = summary_agent.get_result(request.code)
        mermaid = flowchart_agent.get_result(summary)
        mermaid = normalize_mermaid(mermaid)
        return {"mermaid": mermaid, "summary": summary}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Flow generation failed: {exc}") from exc


@app.post("/chat")
async def get_chat_response(request: ChatRequest) -> Dict[str, str]:
    try:
        chat_agent = TutorChatAgent(llm, request.code, request.summary, request.mermaid)
        response = chat_agent.get_result(request.messages)
        return {"content": response}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Chat response failed: {exc}") from exc