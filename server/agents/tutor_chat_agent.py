from typing import Dict, List

from core.prompt_library import CHAT_SYSTEM_PROMPT
from llm.base import BaseLLM


class TutorChatAgent:
    def __init__(self, llm: BaseLLM, code: str, summary: str, mermaid: str):
        self.llm = llm
        self.system_prompt = CHAT_SYSTEM_PROMPT.format(
            code=code, summary=summary, mermaid=mermaid
        )

    def get_result(self, history: List[Dict[str, str]]) -> str:
        return self.llm.get_result_with_history(self.system_prompt, history)
