from typing import Dict, List

from openai import OpenAI

from core.config import get_openai_api_key
from llm.base import BaseLLM


class OpenAILLM(BaseLLM):
    def __init__(self, name: str):
        super().__init__(name)
        self.client = OpenAI(api_key=get_openai_api_key())

    def get_result(self, system_prompt: str, user_prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        return response.choices[0].message.content or ""

    def get_result_with_history(
        self, system_prompt: str, chat_history: List[Dict[str, str]]
    ) -> str:
        response = self.client.chat.completions.create(
            model=self.name,
            messages=[{"role": "system", "content": system_prompt}] + chat_history,
        )
        return response.choices[0].message.content or ""
