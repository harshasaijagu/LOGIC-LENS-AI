from core.prompt_library import SUMMARY_SYSTEM_PROMPT
from llm.base import BaseLLM


class SummaryAgent:
    def __init__(self, llm: BaseLLM):
        self.llm = llm

    def get_result(self, code: str) -> str:
        return self.llm.get_result(SUMMARY_SYSTEM_PROMPT, code)
